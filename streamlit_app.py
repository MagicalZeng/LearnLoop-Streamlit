"""Open the authenticated LearnLoop release on the Streamlit server."""
import hashlib
import importlib
import io
import os
import runpy
import sys
import tempfile
import threading
import zipfile
from pathlib import Path, PurePosixPath

import streamlit as st
from cryptography.fernet import Fernet, InvalidToken


@st.cache_resource(show_spinner=False)
def unpack_release(release_sha, key_tag, _ciphertext, _key):
    # Both the file digest and the key fingerprint select the cache entry.
    # Authenticate the entire release before extracting any files.
    data = Fernet(_key).decrypt(_ciphertext)
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        required = {"streamlit_app.py", "backend/app.py", "frontend/index.html", "sources/curriculum.json"}
        if not required.issubset(archive.namelist()):
            raise ValueError("Incomplete release")
        for name in archive.namelist():
            member = PurePosixPath(name)
            if (not member.parts or member.is_absolute() or ".." in member.parts or "\\" in name
                    or ":" in name or (member.parts[0] not in {"backend", "frontend", "sources"}
                                       and name != "streamlit_app.py")):
                raise ValueError("Invalid release member")
        destination = Path(tempfile.mkdtemp(prefix=f"learnloop-{release_sha[:16]}-"))
        archive.extractall(destination)
    return destination


@st.cache_resource(show_spinner=False)
def run_lock():
    # runpy temporarily modifies the process-wide __main__ module and sys.argv.
    return threading.RLock()


def activate_release(source):
    """Select this release even when Streamlit kept the previous Python process."""
    backend_file = getattr(sys.modules.get("backend"), "__file__", None)
    previous = Path(backend_file).resolve().parents[1] if backend_file else None
    if previous is not None and previous != source:
        # Merely changing sys.path leaves backend.storage.ROOT, route closures,
        # and all future imports bound to the old extracted package.
        for name in tuple(sys.modules):
            if name == "backend" or name.startswith("backend."):
                sys.modules.pop(name, None)
        if previous.name.startswith("learnloop-"):
            sys.path[:] = [entry for entry in sys.path if entry != str(previous)]
        importlib.invalidate_caches()
    source_path = str(source)
    if sys.path[:1] != [source_path]:
        sys.path[:] = [source_path, *(entry for entry in sys.path if entry != source_path)]


try:
    release_key = st.secrets.get("LEARNLOOP_RELEASE_KEY")
except FileNotFoundError:
    release_key = None
release_key = release_key or os.environ.get("LEARNLOOP_RELEASE_KEY")
if not isinstance(release_key, str) or not release_key.strip():
    st.info("LearnLoop 尚未启用，请联系项目维护者完成部署。")
    st.stop()

try:
    key_bytes = release_key.strip().encode("ascii")
    ciphertext = Path(__file__).with_name("learnloop.release").read_bytes()
    release_sha = hashlib.sha256(ciphertext).hexdigest()
    source = unpack_release(release_sha, hashlib.sha256(key_bytes).hexdigest(), ciphertext, key_bytes)
except (InvalidToken, ValueError, OSError, zipfile.BadZipFile):
    st.error("LearnLoop 暂时无法启动，请联系项目维护者检查部署配置。")
    st.stop()

with run_lock():
    activate_release(source)
    runpy.run_path(str(source / "streamlit_app.py"), run_name="__main__",
                   init_globals={"LEARNLOOP_RELEASE_SHA": release_sha})
