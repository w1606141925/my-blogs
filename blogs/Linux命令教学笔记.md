# Linux 命令教学笔记（系统化全景版）

> 目标：作为教学/自学讲义，覆盖 Linux 常用命令体系（从入门到运维实战）。  
> 说明：Linux 生态庞大，不存在“绝对全部命令”；本文按“高频+核心原理+实战”组织，足以支撑系统学习。

---

## 1. Linux 基础认知

### 1.1 发行版与包管理
- Debian/Ubuntu：`apt`
- RHEL/CentOS/Fedora：`yum`/`dnf`
- Arch：`pacman`
- openSUSE：`zypper`

### 1.2 Shell
- 常见 shell：`bash`、`zsh`、`fish`
- 查看当前 shell：`echo $SHELL`
- 切换 shell（需安装）：`chsh -s /bin/zsh`

### 1.3 目录结构（FHS）
- `/` 根目录
- `/home` 用户家目录
- `/etc` 配置文件
- `/var` 可变数据（日志、缓存）
- `/usr` 用户级程序与库
- `/bin` `/sbin` 基础命令
- `/tmp` 临时文件
- `/dev` 设备文件
- `/proc` 内核/进程虚拟文件系统
- `/sys` 内核设备信息

---

## 2. 帮助与自查（先学会“查”）

- 命令帮助：`command --help`
- 手册：`man command`
- 查看命令路径：`which command` / `type command`
- apropos 搜索：`apropos keyword`
- shell 内建帮助：`help cd`

---

## 3. 路径、文件与目录操作

### 3.1 导航命令
```bash
pwd                  # 当前目录
ls                   # 列目录
ls -lah              # 详细+人类可读+显示隐藏文件
cd /path             # 切目录
cd ..                # 上一级
cd ~                 # 家目录
```

### 3.2 文件与目录增删改
```bash
touch a.txt                  # 创建空文件/更新时间戳
mkdir dir                    # 创建目录
mkdir -p a/b/c               # 递归创建
cp a.txt b.txt               # 复制文件
cp -r dir1 dir2              # 复制目录
mv old.txt new.txt           # 移动/重命名
rm a.txt                     # 删除文件
rm -r dir                    # 删除目录
rm -rf dir                   # 强制递归删除（高危）
rmdir empty_dir              # 删除空目录
```

### 3.3 查看文件内容
```bash
cat file.txt                 # 全部输出
tac file.txt                 # 倒序输出
less file.txt                # 分页查看（推荐）
head -n 20 file.txt          # 前20行
tail -n 20 file.txt          # 后20行
tail -f app.log              # 实时追踪日志
nl file.txt                  # 带行号
wc -lwm file.txt             # 行/词/字节统计
```

---

## 4. 通配符、重定向、管道

### 4.1 通配符
- `*` 任意长度字符
- `?` 单个字符
- `[abc]` 字符集合
- `[0-9]` 范围

### 4.2 重定向
```bash
cmd > out.txt          # 覆盖写入标准输出
cmd >> out.txt         # 追加写入标准输出
cmd 2> err.txt         # 标准错误
cmd > all.txt 2>&1     # 输出+错误都写入
cmd < in.txt           # 输入重定向
```

### 4.3 管道
```bash
cat access.log | grep 500 | wc -l
```

---

## 5. 文本处理三剑客：grep / sed / awk

### 5.1 grep（搜索）
```bash
grep "error" app.log
grep -i "error" app.log           # 忽略大小写
grep -r "TODO" .                  # 递归搜索
grep -n "main" a.c                # 显示行号
grep -E "GET|POST" access.log     # 扩展正则
```

### 5.2 sed（流编辑）
```bash
sed 's/old/new/g' file.txt
sed -n '1,10p' file.txt
sed -i 's/127.0.0.1/0.0.0.0/g' config.ini
```

### 5.3 awk（列处理）
```bash
awk '{print $1,$3}' data.txt
awk -F, '{print $1,$2}' users.csv
awk '$3 > 100 {print $0}' score.txt
```

---

## 6. 查找与定位

```bash
find . -name "*.log"
find /var -type f -size +100M
find . -mtime -7
find . -type f -exec grep -H "Exception" {} \;
locate nginx.conf
whereis python
which python3
```

---

## 7. 权限与所有权（重点）

### 7.1 权限模型
- 三类主体：`u`(owner), `g`(group), `o`(others)
- 三种权限：`r`(4), `w`(2), `x`(1)
- 示例：`rwxr-xr--` -> `754`

### 7.2 常用命令
```bash
ls -l
chmod 644 file.txt
chmod -R 755 script_dir
chown user:group file.txt
chgrp dev file.txt
umask 022
```

### 7.3 特殊权限
```bash
chmod u+s /path/to/bin   # SUID
chmod g+s /path/to/dir   # SGID
chmod +t /tmp/myshare    # Sticky bit
```

---

## 8. 用户与组管理

```bash
whoami
id
who
w
passwd
sudo -l

useradd -m alice
usermod -aG sudo alice
userdel -r alice

groupadd dev
groupdel dev
```

---

## 9. 进程与作业控制

### 9.1 进程查看
```bash
ps aux
ps -ef
top
htop            # 需安装
pgrep nginx
pidof sshd
```

### 9.2 进程控制
```bash
kill 1234
kill -9 1234
pkill -f "python app.py"
nice -n 10 command
renice 5 -p 1234
```

### 9.3 前后台任务
```bash
command &
jobs
fg %1
bg %1
nohup command > nohup.out 2>&1 &
```

---

## 10. systemd 与服务管理

```bash
systemctl status nginx
systemctl start nginx
systemctl stop nginx
systemctl restart nginx
systemctl enable nginx
systemctl disable nginx
systemctl daemon-reload

journalctl -u nginx
journalctl -xe
journalctl --since "2026-02-01"
```

---

## 11. 软件包管理

### 11.1 apt（Ubuntu/Debian）
```bash
sudo apt update
sudo apt upgrade -y
sudo apt install nginx -y
sudo apt remove nginx -y
sudo apt purge nginx -y
sudo apt autoremove -y
apt search redis
apt show redis
```

### 11.2 yum/dnf（RHEL/Fedora）
```bash
sudo dnf check-update
sudo dnf install nginx -y
sudo dnf remove nginx -y
sudo dnf info nginx
```

### 11.3 其他
```bash
sudo pacman -Syu
sudo zypper refresh
sudo snap install code --classic
```

---

## 12. 网络管理与排障

### 12.1 网络基础
```bash
ip a
ip r
ip link
hostname
hostnamectl
```

### 12.2 连通性与端口
```bash
ping 8.8.8.8
traceroute example.com
tracepath example.com
ss -tulpen
netstat -tulnp      # 老工具，部分系统可能无
lsof -i :8080
```

### 12.3 DNS 与 HTTP 测试
```bash
nslookup example.com
dig example.com +short
curl -I https://example.com
curl -L -o file.zip https://example.com/file.zip
wget https://example.com/file.tar.gz
```

### 12.4 防火墙
```bash
sudo ufw status
sudo ufw allow 22/tcp
sudo ufw enable

sudo firewall-cmd --state
sudo firewall-cmd --add-service=http --permanent
sudo firewall-cmd --reload
```

---

## 13. SSH 与远程操作

```bash
ssh user@host
ssh -p 2222 user@host
scp file.txt user@host:/tmp/
scp -r dir user@host:/tmp/
rsync -avz ./dir/ user@host:/data/dir/
```

### 13.1 SSH 密钥
```bash
ssh-keygen -t ed25519 -C "you@example.com"
ssh-copy-id user@host
```

---

## 14. 磁盘、分区与文件系统

```bash
lsblk
blkid
df -h
du -sh *
du -h --max-depth=1 /var
fdisk -l
mount /dev/sdb1 /mnt/data
umount /mnt/data
```

### 14.1 文件系统与配额（示意）
```bash
mkfs.ext4 /dev/sdb1
tune2fs -l /dev/sdb1
```

### 14.2 LVM（常见）
```bash
pvcreate /dev/sdb
vgcreate vg_data /dev/sdb
lvcreate -n lv_app -L 20G vg_data
mkfs.xfs /dev/vg_data/lv_app
```

---

## 15. 压缩与归档

```bash
tar -czvf backup.tar.gz /data
tar -xzvf backup.tar.gz -C /restore
tar -cJvf backup.tar.xz /data
gzip file
gunzip file.gz
zip -r a.zip dir
unzip a.zip
```

---

## 16. 时间、计划任务与定时执行

```bash
date
timedatectl
cal
hwclock
```

### 16.1 cron
```bash
crontab -e
crontab -l
```

示例（每天凌晨 2 点备份）：
```cron
0 2 * * * /usr/local/bin/backup.sh >> /var/log/backup.log 2>&1
```

### 16.2 一次性任务
```bash
at now + 10 minutes
atq
atrm 1
```

---

## 17. 日志管理

```bash
journalctl -b
journalctl -u sshd --since "1 hour ago"
tail -f /var/log/syslog
tail -f /var/log/messages
```

### 17.1 logrotate（概念）
- 作用：按大小/时间轮转日志，防止日志占满磁盘。
- 配置目录：`/etc/logrotate.d/`

---

## 18. Shell 脚本基础（Bash）

### 18.1 最小脚本
```bash
#!/usr/bin/env bash
set -euo pipefail
echo "Hello Linux"
```

### 18.2 变量与参数
```bash
name="linux"
echo "$name"
echo "$1"         # 第1个参数
echo "$#"         # 参数个数
echo "$@"         # 全部参数
```

### 18.3 条件判断
```bash
if [[ -f /etc/passwd ]]; then
  echo "exists"
else
  echo "not found"
fi
```

### 18.4 循环
```bash
for i in {1..5}; do
  echo "$i"
done

while read -r line; do
  echo "$line"
done < input.txt
```

### 18.5 函数
```bash
log_info() {
  echo "[INFO] $*"
}
log_info "start..."
```

---

## 19. 性能分析与系统观测

```bash
uptime
free -h
vmstat 1 5
iostat -x 1 3      # 需安装 sysstat
mpstat -P ALL 1 3  # 需安装 sysstat
sar -n DEV 1 3     # 需安装 sysstat
dmesg | tail -n 50
```

---

## 20. 安全基础（必会）

```bash
sudo -V
visudo
getenforce         # SELinux 状态
sestatus
aa-status          # AppArmor 状态（Ubuntu 常见）
```

安全建议：
- 禁用 root 远程登录，使用普通用户 + `sudo`
- 使用 SSH 密钥并关闭弱密码
- 定期更新补丁与依赖
- 最小权限原则（用户、文件、端口）

---

## 21. 常见故障排查流程（模板）

1. 明确现象：报错时间、范围、是否可复现  
2. 查日志：`journalctl`、应用日志、内核日志  
3. 查资源：CPU/内存/磁盘/IO/连接数  
4. 查变更：最近发布、配置修改、依赖升级  
5. 最小化验证：在测试环境复现  
6. 先止血再根因：回滚、限流、扩容、降级  
7. 复盘与自动化：监控、告警、SOP、测试用例

---

## 22. 高频命令速查表

```bash
# 文件
ls -lah
cp -r src dst
mv a b
rm -rf dir

# 文本
grep -R "keyword" .
sed -i 's/a/b/g' file
awk -F, '{print $1}' data.csv

# 查找
find . -name "*.sh"
find /var/log -type f -mtime -1

# 进程
ps -ef | grep nginx
pkill -f "python app.py"

# 网络
ip a
ss -tulpen
curl -I https://example.com

# 系统
df -h
du -sh *
free -h
top
```

---

## 23. 教学建议（怎么用这份笔记）

1. 先掌握第 2~7 章（基础命令、文本处理、权限）。  
2. 再练第 8~14 章（用户、进程、服务、网络、磁盘）。  
3. 最后学第 18~20 章（脚本、性能、安全），并做故障排查演练。  

建议每个命令都做三步：
- 先 `--help`/`man` 看参数
- 在测试目录跑最小例子
- 写成脚本沉淀为可复用工具

---

## 24. 练习题（附参考方向）

1. 统计 `/var/log` 下近 24 小时新增日志文件数量。  
2. 找出占用磁盘最大的前 20 个文件。  
3. 检查 8080 端口是否被占用，并定位进程。  
4. 写一个 Bash 脚本：检测服务是否存活，不在则重启并记录日志。  
5. 使用 `rsync` 将本地目录增量同步到远程服务器。  

---

## 25. 进阶学习路线

- 正则表达式深入（BRE/ERE/PCRE 差异）
- Bash 工程化（模块化、日志、错误处理）
- systemd 单元文件编写
- 容器基础（Docker/Podman 常用命令）
- 可观测性（Prometheus + Grafana + Loki）
- 配置管理（Ansible）

---

## 附录 A：危险命令清单（谨慎）

```bash
rm -rf /
chmod -R 777 /
dd if=/dev/zero of=/dev/sda
mkfs.ext4 /dev/sda
```

> 所有高危命令先确认环境（测试机/生产机）、路径、设备名，再执行。

---

## 附录 B：命令学习方法论

- 以任务驱动学命令，而不是背参数。
- 每学一个命令，至少完成一个真实场景。
- 建立个人命令仓库（脚本 + 注释 + 示例输入输出）。

> 结语：Linux 学习的关键不是“记住全部命令”，而是“用文档+man 快速定位并组合命令解决问题”。
