# 🌱 心情日记

每天给心情打 1–5 分，用一句话记下当天的感受。保存后可以查看最近 7 天的变化曲线，没记录的日期会留空。
选择过去的日期可以补记，同一天再次保存会更新原记录。

## 首次运行

本项目使用 Python 3.12 和 Streamlit。在终端进入包含 `app.py` 的文件夹，按系统运行下面的命令。

### macOS 或 Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

在浏览器打开 [心情日记](http://127.0.0.1:8501)。如果端口已被占用，请打开终端显示的地址。
按 `Ctrl+C` 停止服务。下次在同一文件夹里执行对应系统的最后一条命令即可。

## 保存和备份

网页默认仅供本机访问。首次运行会在 `app.py` 旁创建 `moods.sqlite3`，关掉网页或重启后记录仍会保留。
备份时先停止服务，再复制这个文件。它包含个人日记，请勿上传到公开仓库。
