# LearnLoop

[进入 LearnLoop 学习工作台](https://lingnan-learnloop.streamlit.app/)

LearnLoop 面向初学编程的学生，研究一次作答怎样帮助系统决定下一步教什么。当前课程围绕闭区间二分查找展开。课程、诊断和判题可以直接使用。

### 连接自己的模型

点击课程顶部的「连接 API」，选择服务商，粘贴该平台的 API Key。提交 AI 提问时，LearnLoop 将本题和作答证据发送给所选服务，费用计入该密钥所属账户。密钥只在当前标签页有效，刷新后需要重新输入。

| 服务商 | 需要填写什么 |
| --- | --- |
| Kimi（月之暗面） | 选择创建密钥的中国站或国际站，粘贴该站的开放平台 API Key。默认模型为 `kimi-k3.1-pro`，可填写其他已获权限的模型 ID。[中国站](https://platform.kimi.com/docs/get-api-key) · [国际站](https://platform.kimi.ai/docs/get-your-api-key) |
| DeepSeek | 粘贴 DeepSeek 开放平台的密钥，默认使用 `deepseek-flash`。[官方接口](https://api-docs.deepseek.com/) |
| 通义千问 Qwen | 选择签发密钥的阿里云百炼地域，或使用控制台提供的工作空间地址，再粘贴密钥。默认使用 `qwen-plus`。[地域与地址](https://help.aliyun.com/zh/model-studio/base-url) |
| OpenAI | 粘贴 OpenAI API 项目密钥，默认使用 `gpt-6.2-astra`。 |
| 自定义兼容接口 | 填写服务商提供的公网 HTTPS Base URL（443 端口）、模型 ID 和密钥。接口需支持 OpenAI 格式的非流式 `/chat/completions`。 |

## 课堂介绍

两位同学可能都找对了中点，却只有一位说得清为什么可以排除半个数组。LearnLoop 用三道题区分这两种情况。需要帮助的同学看数组图，逐步检查哪些位置可以排除；已经掌握的同学直接挑战目标不存在的情况。最后，两人都用一组新数据独立作答。我们已经可以演示这种分流，下一步要检验它能否提高独立解题能力。

## 当前版本使用的数据

| 材料 | 课程实际使用量 | 教学用途 |
| --- | --- | --- |
| 自编课程 | 3 个阶段、9 章，每章 1 道检查题 | 从列表下标学到二分查找的边界与复杂度 |
| 起点诊断 | 3 道初测、2 套图示引导、1 道提高挑战、3 道分支复测题 | 按作答分流，每名学生随后完成对应的新题 |
| 编程练习 | 2 道表达式补全，共用 9 组边界输入 | 检查循环条件与中点计算，展示第一个失败用例 |
| 自适应追问 | 90 组由规则构造的数组和目标值 | 从候选输入中选能区分不同解法的题 |
| Canterbury QuestionBank | 656 道原题中有 7 道带二分查找标签，选用 4 道 | 阅读教师命题与原解析。[原始题库](https://web-cat.org/questionbank/) |
| CodeStream V1 | 原库 5,482 次提交，选取 2 道搜索题中 6 位匿名提交者的 12 份代码，组成 6 组前后对照 | 比较同一人修改代码后的判题变化。[原始数据](https://data.mendeley.com/datasets/n77t7z9zcr/1) |

## 与原 Flash Talk 的对照

| 原 PPT | 当前实现 |
| --- | --- |
| 第 1–2 页提出根据每次回答调整下一步教学 | 学生既可按章学习，也可先诊断并得到有理由的下一步推荐 |
| 第 3 页提出五项职责共享学习档案 | Python 规则完成诊断、选题、评分和档案更新；导师结合章节与本次作答提供讲解。自由提问使用一个模型 |
| 第 4 页以示例 A、B 演示两条路径 | 已实现排除区间图解和目标不存在的挑战，并增加中点复习分支，每条分支都有独立复测 |
| 第 5 页提出 Streamlit、LangGraph、课程检索、SQLite 和教师复核 | 当前使用 Streamlit、Flask、Python 状态机及 SQLite，按题目关联章节。LangGraph 编排、通用检索、教师审核工作流尚未实现；递归仍是扩展方向 |
| 第 6 页提出用相同模型和材料对比单模型聊天助教 | 项目已验证判题、分流和复测行为。学习增益、下一题匹配度、反馈质量、耗时和成本的对照实验仍待实施 |

## 部署到 Streamlit Community Cloud

选择本仓库的 `streamlit_app.py` 作为入口，Python 版本选 3.11。在应用设置的 **Secrets** 中添加维护者提供的 `LEARNLOOP_RELEASE_KEY`。这个密钥用于在服务器上验证和解密随仓库发布的 `learnloop.release`。

本地运行时可用环境变量传入上述密钥，然后执行以下命令。

```sh
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

练习进度默认写入运行环境的 `~/.learnloop/streamlit.sqlite3`。自管服务可通过 `LEARNLOOP_STREAMLIT_DB` 指向可持久保存的磁盘。Community Cloud 的运行磁盘可能重置。
