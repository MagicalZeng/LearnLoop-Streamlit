# LearnLoop

[进入 LearnLoop 学习工作台](https://lingnan-learnloop.streamlit.app/)

LearnLoop 是一个编程学习工作台。选择学习阶段后，可以按章节阅读、运行代码练习，并根据边界测试和诊断题的反馈复习。组员打开同一个应用链接，各自在自己的浏览器中保留作答进度。

## 部署到 Streamlit Community Cloud

选择本仓库的 `streamlit_app.py` 作为入口，Python 版本选 3.11。在应用设置的 **Secrets** 中添加维护者提供的 `LEARNLOOP_RELEASE_KEY`。这个密钥用于在服务器上验证和解密随仓库发布的 `learnloop.release`。需要启用 AI 讲解时，可另外设置 `LEARNLOOP_OPENAI_API_KEY`。章节、代码评测和学习诊断可以独立使用。

本地运行时可用环境变量传入上述密钥，然后执行以下命令。

```sh
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

练习进度默认写入运行环境的 `~/.learnloop/streamlit.sqlite3`。自管服务可通过 `LEARNLOOP_STREAMLIT_DB` 指向可持久保存的磁盘。Community Cloud 的运行磁盘可能重置。
