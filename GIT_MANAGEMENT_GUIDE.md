# Git和GitHub代码管理指南

本文档提供了使用Git和GitHub进行IT岗位求职记录系统代码管理的详细操作步骤。

## 1. 安装Git

如果您的系统尚未安装Git，请先下载并安装：
- [Git官方下载页面](https://git-scm.com/downloads)

安装完成后，在命令行中验证安装：
```bash
# Windows
git --version

# macOS/Linux
git --version
```

## 2. Git基本配置

首次使用Git时，需要配置用户名和邮箱：

```bash
# 设置全局用户名
git config --global user.name "Your Name"

# 设置全局邮箱
git config --global user.email "your.email@example.com"

# 验证配置
git config --list
```

## 3. 创建GitHub仓库

1. 登录[GitHub](https://github.com/)
2. 点击右上角的`+`图标，选择`New repository`
3. 填写仓库信息：
   - Repository name: `job_record_system`
   - Description: (可选) `IT岗位求职记录系统`
   - 选择公开或私有仓库
   - 不要初始化README.md（我们已经有一个）
4. 点击`Create repository`

## 4. 本地仓库初始化与远程关联

在项目目录中执行以下命令：

```bash
# 初始化本地Git仓库
git init

# 添加所有文件到暂存区
git add .

# 提交到本地仓库
git commit -m "Initial commit"

# 关联到远程GitHub仓库
git remote add origin https://github.com/你的用户名/job_record_system.git

# 推送到远程仓库
git push -u origin master
```

首次推送可能需要输入GitHub账号凭据。

## 5. 日常代码管理操作

### 5.1 拉取远程更新

从GitHub拉取最新代码：

```bash
# 拉取主分支更新
git pull origin master

# 或拉取特定分支
git pull origin 分支名
```

### 5.2 推送本地更新

提交本地修改到GitHub：

```bash
# 添加修改的文件
git add .

# 或添加特定文件
git add 文件名

# 提交修改
git commit -m "描述您的修改"

# 推送到远程仓库
git push origin master
```

### 5.3 创建和切换分支

```bash
# 创建新分支
git branch 分支名

# 切换到新分支
git checkout 分支名

# 创建并切换到新分支
git checkout -b 分支名

# 列出所有分支
git branch -a
```

### 5.4 分支合并

```bash
# 切换到主分支
git checkout master

# 合并其他分支到主分支
git merge 分支名
```

### 5.5 克隆仓库

要在另一台计算机上克隆此仓库：

```bash
git clone https://github.com/你的用户名/job_record_system.git
cd job_record_system
pip install -r requirements.txt
```

## 6. 常见问题解决

### 6.1 解决合并冲突

当多人同时修改同一文件时可能发生冲突。解决步骤：
1. 打开冲突文件，找到冲突标记（<<<<<<<, =======, >>>>>>>）
2. 手动编辑文件，保留所需内容并删除冲突标记
3. 提交修改：
   ```bash
   git add 冲突文件名
   git commit -m "解决合并冲突"
   git push
   ```

### 6.2 忘记GitHub密码或Token

1. 在GitHub上生成个人访问令牌：
   - 进入GitHub设置 > Developer settings > Personal access tokens
   - 生成新令牌，设置适当的权限
   - 复制生成的令牌（仅显示一次）

2. 使用令牌代替密码进行身份验证

## 7. Trae代码管理

Trae AI是一个强大的IDE，集成了Git功能。您可以：

1. 直接在Trae中打开项目文件夹
2. 使用内置终端执行Git命令
3. 通过Trae的Git工具面板查看修改、提交和推送代码

## 8. 团队协作建议

- 每次开始工作前先拉取最新代码
- 完成特定功能后提交代码
- 使用有意义的提交消息
- 大型功能开发使用分支
- 定期合并和推送更新

---

通过遵循本指南，您可以有效地管理IT岗位求职记录系统的代码版本，并与团队成员协作开发。