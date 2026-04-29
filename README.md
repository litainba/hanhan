# Multi-Agent MVP

这是一个多 Agent 协同运营自动化系统 MVP，演示了 **信息收集 → 分析决策 → 执行操作** 的流程。

## 运行方式

1. 安装依赖：
```bash
pip install -r requirements.txt
```

2. 设置 API Key：
在 `config.py` 中填写你的 OpenAI API Key

3. 运行主程序：
```bash
python main.py
```

4. 输入任务描述，系统会输出三个 Agent 的协作结果。