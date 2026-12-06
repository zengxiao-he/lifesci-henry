# Week 2 · Lab：把工具跑起来

今天的目标：下课前完成这四件事。

- [ ] 注册 GitHub，建好自己的仓库
- [ ] 登录 Codex，打开项目文件夹
- [ ] 用一句话让 AI 写出并运行第一个程序
- [ ] 把代码上传到自己的 GitHub 仓库

---

## 第 1 步：注册 GitHub，新建仓库

1. 打开 https://github.com → **Sign up**
2. 邮箱用常用的（QQ / 163 / 学校邮箱都可以），用户名建议英文名 + 数字
3. 完成人机验证，去邮箱收验证码
4. 登录后点右上角 **“+” → New repository**
5. 名字：`lifesci-你的名字`（例如 `lifesci-eric`），勾选 **Add a README** → **Create repository**

**常见问题**
- 网页打不开 / 很慢：开 VPN
- 人机验证加载不出来：刷新，或换 Chrome / Edge
- 收不到验证码：看垃圾邮件箱，或换一个邮箱

## 第 2 步：打开 Codex

1. 打开 Codex，用自己的账号登录
2. 在电脑上新建文件夹 `lifesci`
3. 在 Codex 里打开这个文件夹

## 第 3 步：第一个程序

把下面这段话复制给 Codex：

```
帮我写一个 Python 程序 hello.py：
问我的名字和我的项目题目，然后打印一句欢迎语。
如果电脑没装 Python，先帮我装好，再运行它。
```

运行成功后，截图发到群里。也可以参考本文件夹里的 [hello.py](hello.py)。

> 好习惯：AI 写完代码，一定要自己跑一下、检查结果对不对。

## 第 4 步：API 是什么

你的程序通过 **API** 给大模型“打电话”：把问题和 Prompt 发过去，拿回回答，再展示给用户。

调用 API 需要一把钥匙 **API Key**：
- 不要发给别人
- **不要上传到 GitHub**
- 获取方式会另行通知

## 第 5 步：上传到你的仓库

打开你的仓库 → **Add file → Upload files** → 拖入 `hello.py` → **Commit changes**

刷新页面能看到 `hello.py` 就成功了。

---

## 作业（下周五前）

把 [一页纸项目说明](../../templates/project-one-pager.md) 写进你自己仓库的 `README.md`。下周课前每人 2 分钟展示。
