# 一、搭建宝塔

## 1、官网地址

```
https://www.bt.cn/new/download.html
```

## 2、安装命令

```sh
Linux：
	yum install -y wget && wget -O install.sh http://download.bt.cn/install/install_6.0.sh && sh install.sh

	url=https://download.bt.cn/install/install_panel.sh;if [ -f /usr/bin/curl ];then curl -sSO $url;else wget -O install_panel.sh $url;fi;bash install_panel.sh ed8484bec（首选）
	
Ubuntu：
	wget -O install.sh http://download.bt.cn/install/install-ubuntu_6.0.sh && sudo bash install.sh
	
Debian：
	wget -O install.sh http://download.bt.cn/install/install-ubuntu_6.0.sh && bash install.sh	
```

##### 注：安装过程中可能会遇到安装失败，大部分原因网络不通，更换可用镜像源即可。

执行宝塔Linux面板安装命令后，会提示如下：

> Do you want to install Bt-Panel to the /www directory now?(y/n): y

保持默认，回复个字母“y”

宝塔面板自动安装完成后，会显示宝塔后台登录地址、username和password。

## 3、命令

输入bt可查看宝塔面板

```json
(pyenv) [root@iZ2zefc6mc9rlods11g60lZ ~]# bt
==================================宝塔面板命令行====================================
(1) 重启面板服务                  (8) 改面板端口                                   |
(2) 停止面板服务                  (9) 清除面板缓存                                 |
(3) 启动面板服务                  (10) 清除登录限制                                |
(4) 重载面板服务                  (11) 设置是否开启IP + User-Agent验证             |
(5) 修改面板密码                  (12) 取消域名绑定限制                            |
(6) 修改面板用户名                (13) 取消IP访问限制                              |
(7) 强制修改MySQL密码             (14) 查看面板默认信息                            |
(22) 显示面板错误日志             (15) 清理系统垃圾                                |
(23) 关闭BasicAuth认证            (16) 修复面板(检查错误并更新面板文件到最新版)    |
(24) 关闭动态口令认证             (17) 设置日志切割是否压缩                        |
(25) 设置是否保存文件历史副本     (18) 设置是否自动备份面板                        |
(26) 关闭面板ssl                  (19) 关闭面板登录地区限制                        |
(28) 修改面板安全入口             (29) 取消访问设备验证                            |
(30) 取消访问UA验证               (32) 开启/关闭【80、443】端口访问面板            |
(0) 取消                                                                           |
====================================================================================
请输入命令编号：
```

# 二、docker安装及docker常用命令

## 1、官网地址

```
https://www.docker.com/
```

## 2、docker安装

### ● 有网安装命令

```json
Linux：
//卸载旧版本
	sudo yum remove docker docker-client docker-client-latest docker-common docker-latest docker-latest-logrotate docker-logrotate docker-engine 
//安装依赖
	sudo yum install -y yum-utils device-mapper-persistent-data lvm2  
//设置 Docker 稳定版存储库：
	sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo  
//安装 Docker 引擎
	sudo yum install docker-ce docker-ce-cli containerd.io 
//运行之后Is this ok [y/N]: 选择Y
//启动 Docker 服务
	sudo systemctl start docker
//验证安装是否成功
	sudo docker run hello-world
//设置Docker开机自启
	sudo systemctl enable docker 
```

### ● 离线安装命令

```json
因为这里要使用离线安装Docker，所以为二进制安装。需要下载二进制文件。下载地址：https://download.docker.com/linux/static/stable/x86_64/
```

选择版本进行下载，下载成功后解压docker包。

```sh
tar -zxvf docker-26.1.3.tgz
```

## 3、安装Docker

将解压出来的`docker`文件内容拷贝或者移动到 `/usr/bin/`目录下

```sh
cp docker/* /usr/bin/
```

然后就可以使用 `docker -v` 或者 `docker info` 命令验证是否可以输出`docker`信息了。因为没有开启守护进程，docker 其他命令还不能使用。所以需要编写`docker.service` 文件加入Linux服务当中并开启守护进程。

编辑文件:

```sh
vim /etc/systemd/system/docker.service
```

添加内容：

```sh
[Unit]
Description=Docker Application Container Engine
Documentation=https://docs.docker.com
After=network-online.target firewalld.service
Wants=network-online.target
  
[Service]
Type=notify
# the default is not to use systemd for cgroups because the delegate issues still
# exists and systemd currently does not support the cgroup feature set required
# for containers run by docker
ExecStart=/usr/bin/dockerd -H unix:///var/run/docker.sock --selinux-enabled=false --default-ulimit nofile=65536:65536
ExecReload=/bin/kill -s HUP $MAINPID
# Having non-zero Limit*s causes performance problems due to accounting overhead
# in the kernel. We recommend using cgroups to do container-local accounting.
LimitNOFILE=infinity
LimitNPROC=infinity
LimitCORE=infinity
# Uncomment TasksMax if your systemd version supports it.
# Only systemd 226 and above support this version.
#TasksMax=infinity
TimeoutStartSec=0
# set delegate yes so that systemd does not reset the cgroups of docker containers
Delegate=yes
# kill only the docker process, not all processes in the cgroup
KillMode=process
# restart the docker process if it exits prematurely
Restart=on-failure
StartLimitBurst=3
StartLimitInterval=60s
  
[Install]
WantedBy=multi-user.target
```

如果需要开启远程服务`ExecStart`属性修改为以下命令：

```sh
ExecStart=/usr/bin/dockerd -H tcp://0.0.0.0:2375 -H unix:///var/run/docker.sock --selinux-enabled=false --default-ulimit nofile=65536:65536

# -H tcp://0.0.0.0:2375 开启远程连接命令
```

添加文件可执行权限

```sh
chmod +x /etc/systemd/system/docker.service
```

配置成功后，重新加载 daemon 服务

```sh
systemctl daemon-reload
```

启动 docker 服务

```sh
systemctl start docker
```

## 4、配置Docker镜像

在目录 `etc` 下面创建一个 `docker` 文件夹，进入 `docker`目录创建 `daemon.json` 文件

```sh
vim daemon.json
```

加入从阿里云申请的镜像源地址。

```sh
{
  "registry-mirrors": ["https://ejes884z.mirror.aliyuncs.com"],
  "log-driver":"json-file",
  "log-opts": {"max-size":"1g", "max-file":"3"},
  "live-restore": true
}

# registry-mirrors 个人镜像源地址, 如果有多个仓库， 在相应的列表里增加即可。
# log-driver log-opts 全局配置容器日志大小，如果不配置没有限制大小，后面有可能会导致磁盘崩盘
# live-restore 更新daemon.json配置文件时，自动加载配置，不用重新启动Docker
```

配置成功后，重新启动Docker

## 5、Docker服务相关命令

### 学习地址

```json
https://www.runoob.com/docker/docker-command-manual.html
```

重新加载配置文件

```sh
systemctl daemon-reload
```

启动 docker 服务

```sh
systemctl start docker
```

查看 docker 服务的运行状态

```sh
systemctl status docker
```

停止运行

```sh
systemctl stop docker
```

重新启动

```sh
systemctl restart docker
```

将 docker 服务设置为开机自动启动

```sh
systemctl enable docker
```

禁用开机自动启动

```sh
systemctl disabled docker
```

查看docker开机自动启动状态 enabled:开启, disabled:关闭

```sh
systemctl is-enabled docker.service
```

查看 docker 版本号

```sh
docker -v

docker version
```

Docker启动所有容器

```sh
docker start $(docker ps -a -q)
```

### 1.查看镜像

```
docker images
```

### 2.查看容器

```
docker ps
```

### 3.删除镜像、删除容器

```
docker rmi -i "镜像ID"
docker rm -i "容器ID"
```

### 4.离线安装,打包保存本地镜像

```java
//打包docker save -o [保存的目标文件名称] [镜像名称]
docker save -o nginx.tar nginx:latest
```

### 5.加载镜像

```java
docker load -i nginx.tar

//load 多个，文件夹中的。其中，“/path/to/directory/” 是存放 tar 包的目录路径。上述命令会找到该目录下的所有 tar 包，并逐一加载进 Docker 中。如果有多个 tar 包，xargs 命令可以批量地为每一个 tar 包执行 docker load -i 命令。
ls /path/to/directory/*.tar | xargs -n 1 docker load -i
```

### 6.修改镜像名称

```java
//把旧镜像的名字，改成仓库要求的新版名字docker tag local-image:tagname new-repo:tagname 
docker tag guignginx:v1.0 leifengyang/guignginx:v1.0
```

### 7.docker start/stop/restart 命令

```
docker start 命令用于启动一个或多个已经创建的容器。
docker stop 命令用于停止一个运行中的容器。
docker restart 命令用于重启容器
```

### 8.Docker build 命令

```
docker build 命令用于从 Dockerfile 构建 Docker 镜像。
docker build 命令通过读取 Dockerfile 中定义的指令，逐步构建镜像，并将最终结果保存到本地镜像库中。
docker build [OPTIONS] PATH | URL | -
```

使用 Dockerfile 构建镜像

#### (1) 创建 Dockerfile，内容如下：

```java
//Dockerfile 示例
FROM ubuntu:20.04
LABEL maintainer="yourname@example.com"
RUN apt-get update && apt-get install -y nginx
COPY index.html /var/www/html/index.html
CMD ["nginx", "-g", "daemon off;"]
```

#### (2)  构建镜像

```
docker build -t mynginx:latest .
```

### 9.docker compose up 命令

#### (1) **启动所有服务并附加到控制台**

```java
docker compose up
//启动 Compose 文件中定义的所有服务，并将日志输出显示在当前终端中。
```

#### (2)  **在后台模式运行服务**

```
docker compose up -d
```

### 10.网络命令

```
docker network ls: 列出所有网络。
docker network create <network>: 创建一个新的网络。
docker network rm <network>: 删除指定的网络。
docker network connect <network> <container>: 连接容器到网络。
docker network disconnect <network> <container>: 断开容器与网络的连接。
```

### 11.Docker pull 命令

```java
//拉取默认标签（latest）的镜像
docker pull ubuntu
//拉取特定标签的镜像
docker pull ubuntu:20.04
```

### 12.Docker push 命令

```java
//推送默认标签（latest）的镜像
docker push myrepo/myimage
//推送特定标签的镜像
docker push myrepo/myimage:1.0
```

### 13.进入容器

```java
//进入容器
docker exec -it 容器ID /bin/bash
//退出
exit
```

### 14.解压tar、gz

```
tar -xvf file.tar
tar -zxvf file.tar.gz
unzip file.zip
```

### 15.docker logs日志

```java
docker logs -f 容器ID
```

### 16.cp复制到新目录

```java
cp -r 源目录/ 目标目录/
```

# 三、centos虚拟机搭建

阿里云开源镜像站

```
https://mirrors.aliyun.com/centos/
```

### 1、网络配置

位置：

```
vi /etc/sysconfig/network-scripts/ifcfg-ens33
```

修改网络配置文件：

```json
TYPE=Ethernet
PROXY_METHOD=none
BROWSER_ONLY=no
BOOTPROTO=static  //修改
DEFROUTE=yes
IPV4_FAILURE_FATAL=no
IPV6INIT=yes
IPV6_AUTOCONF=yes
IPV6_DEFROUTE=yes
IPV6_FAILURE_FATAL=no
IPV6_ADDR_GEN_MODE=stable-privacy
NAME=ens33
UUID=ce97ed68-b4f2-43c2-98c1-757b6d1829f6
DEVICE=ens33
ONBOOT=yes  //修改
IPADDR=192.168.2.72   //修改
GATEWAY=192.168.2.1   //修改
DNS1=114.114.114.114  //修改
DNS2=8.8.8.8   //修改

```

### 2、需配置VMware-编辑-虚拟网络编辑器

桥接：无需配置，如果宿主机ip和虚拟机ip在同一网段，则可ping通

NAT：NAT设置中的网关需与ifcfg-ens33的GATEWAY一致，且子网ip应为192.168.2.0（最后一位为0），子网掩码：255.255.255.0，	DHCP设置的起始IP地址和结束IP地址应保证此系统的ip在此范围之内。

# 四、git使用及gitlab的搭建与维护

## 1、设置用户名和邮箱

```
git config --global user.name "用户名"
git config --global user.email "邮箱"
```

## 2、提交命令

```java
//添加暂存区
git add 文件名
//提交本地库
git commit -m “日志信息” 文件名
git commit -m “日志信息” . 
//git push 别名 分支 推送本地分支到远程仓库
git push -u origin "master"
```

## 3、克隆项目

```
git clone 远程地址
```

## 4、git分支

```java
//查看分支
git branch -v
//创建分支
git branch 分支名
//切换分支
git checkout 分支名
//合并分支
git merge 分支名
```

## 5、首次初始化项目

```JSON
//初始化本地仓库：
git init
//将当前目录下所有的修改或新增的文件添加到暂存区
git add .
//用于将暂存中的更改创建为一次提交
git commit -m '提交备注名称'
//建立本地仓库和远程仓库关系并推送
git remote add origin  http://ip地址+端口/路径/(项目名称).git
```

# 五、docker容器部署

## ● docker部署Mysql

### 1.拉取Mysql镜像

```java
docker pull swr.cn-north-4.myhuaweicloud.com/ddn-k8s/docker.io/mysql:8.0
    
# docker pull mysql
```

### 2.挂在到本地目录

```java
mkdir -p E:/Mapping/root/mysql/data 
mkdir -p E:/Mapping/root/mysql/logs 
mkdir -p E:/Mapping/root/mysql/conf
    
mkdir -p /root/data/mysql/data 
mkdir -p /root/data/mysql/logs 
mkdir -p /root/data/mysql/conf
```

### 3.在E:\Mapping\root\mysql\conf创建my.cnf

```java
touch /root/data/mysql/conf/my.cnf        ---linux
手动创建  ---windows
```

### 4.创建容器,将数据,日志,配置文件映射到本机

```java
docker run -p 3306:3306 --name mysql -v E:/Mapping/root/mysql/conf:/etc/mysql/conf.d -v E:/Mapping/root/mysql/logs:/logs -v E:/Mapping/root/mysql/data:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=root  -d swr.cn-north-4.myhuaweicloud.com/ddn-k8s/docker.io/mysql:8.0

docker run -p 3306:3306 --name mysql-docker -v /root/data/mysql/conf:/etc/mysql/conf.d -v /root/data/mysql/logs:/logs -v /root/data/mysql/data:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=root  -d mysql:latest
```

### 5.检查MySQL是否启动成功

```java
docker ps -a
```

### 6.进入容器中的 MySQL

```java
docker exec -it mysql mysql -u root -p

exit //退出
```

### 7.更改root账户密码

```java
ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_password';
```

允许 `root` 用户从任何 IP 地址连接

```java
ALTER USER 'root'@'%' IDENTIFIED BY 'new_password'
```

### 8.**刷新权限**：

更改密码后，执行以下命令使更改生效

```java
FLUSH PRIVILEGES;
```

## ● docker部署dm

### 1.拉取dm镜像







```java
docker pull swr.cn-north-4.myhuaweicloud.com/ddn-k8s/docker.io/mysql:8.0
//https://www.dameng.com/list_103.html  官网下载达梦数据库镜像
# docker pull mysql
```

### 3.在E:\Mapping\root\mysql\conf创建my.cnf

```java
docker run -d -p 5236:5236 --restart=always --name dm --privileged=true -e PAGE_SIZE=16 -e LD_LIBRARY_PATH=/opt/dmdbms/bin -e INSTANCE_NAME=dm -v /data/dm:/opt/dmdbms/data dm8_single:dm8_20240715_rev232765_x86_rh6_64
    
    
    SYSDBA_dm001

```



```java
touch /root/data/mysql/conf/my.cnf        ---linux
手动创建  ---windows
```

### 4.创建容器,将数据,日志,配置文件映射到本机

```java
docker run -p 3306:3306 --name mysql -v E:/Mapping/root/mysql/conf:/etc/mysql/conf.d -v E:/Mapping/root/mysql/logs:/logs -v E:/Mapping/root/mysql/data:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=root  -d swr.cn-north-4.myhuaweicloud.com/ddn-k8s/docker.io/mysql:8.0

docker run -p 3306:3306 --name mysql-docker -v /root/data/mysql/conf:/etc/mysql/conf.d -v /root/data/mysql/logs:/logs -v /root/data/mysql/data:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=root  -d mysql:latest
```

### 5.检查MySQL是否启动成功

```java
docker ps -a
```

### 6.进入容器中的 MySQL

```java
docker exec -it mysql mysql -u root -p

exit //退出
```

### 7.更改root账户密码

## ● docker部署nacos

### · docker部署nacos-mysql

#### 1.Docker 拉取镜像

```java
docker pull nacos/nacos-server
```

#### 2、挂载目录

```java
mkdir -p E:/Mapping/root/nacos/logs/                      
mkdir -p E:/Mapping/root/nacos/conf/	
    
mkdir -p /root/data/nacos/conf/ 
mkdir -p /root/data/nacos/logs/
```

#### 3、启动nacos并复制文件到宿主机，关闭容器

##### （1）启动容器

```
docker run -p 8848:8848 --name nacos -d nacos/nacos-server
docker run -p 18848:8848 --name nacos-dm -d blogxiao/nacos-dm:amd
```

##### （2）复制文件

```
docker cp nacos:/home/nacos/logs/ E:/Mapping/root/nacos/
docker cp nacos:/home/nacos/conf/ E:/Mapping/root/nacos/

docker cp nacos-dm:/home/nacos/logs/ /root/data/nacos/
docker cp nacos-dm:/home/nacos/conf/ /root/data/nacos/
```

##### （3）删除容器

```
docker rm -f nacos
```

#### 4、mysql中创建nacos所需的表

- mysql中新建一个库，名字可自定义，这里就用nacos-config
- 从[github](https://github.com/alibaba/nacos/blob/master/config/src/main/resources/META-INF/nacos-db.sql)中找到创建表的文件，在nacos-config库中执行，创建所需的表

#### 5、再次启动nacos

```java
docker run -d
--name nacos															 
-p 8848:8848  -p 9848:9848 -p 9849:9849
--privileged=true
-e JVM_XMS=256m
-e JVM_XMX=256m
-e MODE=standalone
-v E:/Mapping/root/nacos/logs/:/home/nacos/logs
-v E:/Mapping/root/nacos/conf/:/home/nacos/conf/
--restart=always
nacos/nacos-server

//单条
docker run -d --name nacos -p 8848:8848  -p 9848:9848 -p 9849:9849 --privileged=true -e JVM_XMS=256m -e JVM_XMX=256m -e MODE=standalone -v E:/Mapping/root/nacos/logs/:/home/nacos/logs -v E:/Mapping/root/nacos/conf/:/home/nacos/conf/ --restart=always nacos/nacos-server
    
    
docker run -d --name nacos-dm -p 18848:8848  -p 19848:9848 -p 19849:9849 --privileged=true -e JVM_XMS=256m -e JVM_XMX=256m -e MODE=standalone -v /root/data/nacos/logs/:/home/nacos/logs -v /root/data/nacos/conf/:/home/nacos/conf/ --restart=always blogxiao/nacos-dm:amd
    

docker run -d --name=nacos-dm \
-e MODE=standalone \
-v /root/application.properties:/home/nacos/conf/application.properties \
-p 18848:8848 -p 19848:9848 \
pkyit/nacos:2.3.2-dm8 Imported from -
    
    
docker run -d --name nacos-dm -p 18848:8848  -p 19848:9848 -p 19849:9849 --privileged=true -e JVM_XMS=256m -e JVM_XMX=256m -e MODE=standalone -v -v /root/application.properties:/home/nacos/conf/application.properties --restart=always pkyit/nacos:2.3.2-dm8
```

#### 语句讲解

1. ##### docker run -d ： 启动容器 -d是后台启动并返回容器id的意思

2. ##### –name nacos ：为容器指定一个名称

3. ##### -p 8848:8848 -p 9848:9848 -p 9849:9849 ： 指定端口映射，注意这里的p不能大写，大写是随机端口映射

4. ##### –privileged=true ： 扩大容器内的权限，将容器内的权限变为root权限，不加的话就是普通用户权限，可能会出现cannot open directory

5. ##### -e JVM_XMS=256m ： 为jvm启动时分配的内存

6. ##### -e JVM_XMX=256m ： 为jvm运行过程中分配的最大内存

7. ##### -e MODE=standalone ： 使用 standalone模式（单机模式）,MODE值有cluster（集群）模式/standalone模式两种，MODE必须大写

8. ##### -v /mydata/nacos/logs/:/home/nacos/logs : 将容器的/home/nacos/logs目录挂载到 /mydata/nacos/logs

9. ##### -v /mydata/nacos/conf/:/home/nacos/conf/： 将容器的/home/nacos/conf目录挂载到 /mydata/nacos/conf

10. ##### –restart=always ：重启docker时，自动启动相关容器

#### 6、修改配置文件

- 主要修改的是application.properties文件

```java
//在宿主机中修改application.properties文件
vim E:/Mapping/root/nacos/conf/application.properties
```

```xml
spring.sql.init.platform=mysql
db.num=1
db.url.0=jdbc:mysql:localhost:3306/Nacos?characterEncoding=utf8&connectTimeout=1000&socketTimeout=30000&autoReconnect=true&useUnicode=true&useSSL=false&serverTimezone=UTC
db.user.0=root
db.password.0=root
```

#### 7.进入容器查看容器中的配置文件

```
## 进入到nacos容器里
docker exec -it nacos /bin/bash

## 查看application.properties文件
cat /home/nacos/conf/application.properties

## 退出容器
exit
```

#### 8.验证是否启动，访问网页

http://ip:8848/nacos/index.html

### · docker部署nacos-dm

#### 1.Docker 拉取镜像

```java
//https://hub.docker.com/r/blogxiao/nacos-dm/tags  镜像地址
//arm
docker pull blogxiao/nacos-dm:arm
//amd
docker pull blogxiao/nacos-dm:amd
```

#### 2、挂载目录

```java
mkdir -p /root/data/nacos/conf/ 
mkdir -p /root/data/nacos/logs/
```

#### 3、启动nacos并复制文件到宿主机，关闭容器

##### （1）启动容器

```
docker run -p 8848:8848 --name nacos -d blogxiao/nacos-dm:amd
docker run -p 18848:8848 --name nacos-dm -d blogxiao/nacos-dm:amd
```

##### （2）复制文件

```
docker cp nacos-dm:/home/nacos/logs/ /root/data/nacos/
docker cp nacos-dm:/home/nacos/conf/ /root/data/nacos/
```

##### （3）删除容器

```
docker rm -f nacos-dm
```

#### 4、dm中创建nacos所需的表

- dm中新建一个库，名字可自定义，这里就用NACOS

- 从[github](https://github.com/alibaba/nacos/blob/master/config/src/main/resources/META-INF/nacos-db.sql)中找到创建表的文件，在NACOS库中执行，创建所需的表(从/root/data/nacos/conf中获取)


#### 5、再次启动nacos

  ```java
docker run -d
--name nacos-dm															 
-p 18848:8848  -p 19848:9848 -p 19849:9849
--privileged=true
-e JVM_XMS=256m
-e JVM_XMX=256m
-e MODE=standalone
-v E:/Mapping/root/nacos/logs/:/home/nacos/logs
-v E:/Mapping/root/nacos/conf/:/home/nacos/conf/
--restart=always
blogxiao/nacos-dm:amd

//单条  
docker run -d --name nacos-dm -p 18848:8848  -p 19848:9848 -p 19849:9849 --privileged=true -e JVM_XMS=256m -e JVM_XMX=256m -e MODE=standalone -v /root/data/nacos/logs/:/home/nacos/logs -v /root/data/nacos/conf/:/home/nacos/conf/ --restart=always blogxiao/nacos-dm:amd
  ```

  #### 语句讲解

  1. ##### docker run -d ： 启动容器 -d是后台启动并返回容器id的意思

  2. ##### –name nacos ：为容器指定一个名称

  3. ##### -p 8848:8848 -p 9848:9848 -p 9849:9849 ： 指定端口映射，注意这里的p不能大写，大写是随机端口映射

  4. ##### –privileged=true ： 扩大容器内的权限，将容器内的权限变为root权限，不加的话就是普通用户权限，可能会出现cannot open directory

  5. ##### -e JVM_XMS=256m ： 为jvm启动时分配的内存

  6. ##### -e JVM_XMX=256m ： 为jvm运行过程中分配的最大内存

  7. ##### -e MODE=standalone ： 使用 standalone模式（单机模式）,MODE值有cluster（集群）模式/standalone模式两种，MODE必须大写

  8. ##### -v /mydata/nacos/logs/:/home/nacos/logs : 将容器的/home/nacos/logs目录挂载到 /mydata/nacos/logs

  9. ##### -v /mydata/nacos/conf/:/home/nacos/conf/： 将容器的/home/nacos/conf目录挂载到 /mydata/nacos/conf

  10. ##### –restart=always ：重启docker时，自动启动相关容器

  #### 6、修改配置文件

  - 主要修改的是application.properties文件

  ```java
//在宿主机中修改application.properties文件
vim /root/nacos/conf/application.properties
  ```

  ```xml
spring.sql.init.platform=dm
db.num=1
db.url.0=jdbc:dm://192.168.1.250:5236?schema=NACOS?characterEncoding=utf8&connectTimeout=1000&socketTimeout=30000&autoReconnect=true&useUnicode=true&useSSL=false&serverTimezone=UTC
db.user.0=SYSDBA
db.password.0=SYSDBA_dm001
db.pool.config.driverClassName=dm.jdbc.driver.DmDriver
  ```

  #### 7.进入容器查看容器中的配置文件

  ```
## 进入到nacos容器里
docker exec -it nacos /bin/bash

## 查看application.properties文件
cat /home/nacos/conf/application.properties

## 退出容器
exit
  ```

  #### 8.验证是否启动，访问网页

  http://ip:18848/nacos/index.html

## ● docker部署minio

### 1.拉取镜像

```java
docker pull minio/minio
```

### 2.创建配置目录及存储目录

```java
mkdir -p E:/Mapping/root/minio/config
mkdir -p E:/Mapping/root/minio/data
```

### 3.创建Minio容器并运行

```java
//多行运行
docker run -p 9000:9000 -p 9090:9090 \
     --net=host \
     --name minio \
     -d --restart=always \
     -e "MINIO_ROOT_USER=admin123" \
     -e "MINIO_ROOT_PASSWORD=admin123" \
     -v E:/Mapping/root/minio/data:/data \
     -v E:/Mapping/root/minio/config:/root/.minio \
     minio/minio server \
     /data --console-address ":9090" -address ":9000"
         
         chmod +x /root/data/minio

```

```java
//单行运行  
docker run -p 9000:9000 -p 9090:9090      --net=host      --name minio      -d --restart=always      -e "MINIO_ROOT_USER=admin123"      -e "MINIO_ROOT_PASSWORD=admin123"      -v E:/Mapping/root/minio/data:/data      -v E:/Mapping/root/minio/config:/root/.minio      minio/minio server      /data --console-address ":9090" -address ":9000"
```

### 4.SpringBoot 整合 MinIO

#### 1.导入依赖

```xml
<!-- https://mvnrepository.com/artifact/io.minio/minio -->
<dependency>
    <groupId>io.minio</groupId>
    <artifactId>minio</artifactId>
    <version>8.4.0</version>
</dependency>
```

#### 2.application.yml 配置信息

```yaml
minio:
  endpoint: http://192.168.119.131:9000 #Minio服务所在地址
  bucketName: smtemolate #存储桶名称
  accessKey: admin123 #访问的key
  secretKey: admin123 #访问的秘钥
```

#### 3.MinioConfig.class配置类

```java
@Data
@Configuration
@ConfigurationProperties(prefix = "minio")
public class MinioConfig {

    private String endpoint;
    private String accessKey;
    private String secretKey;
    private String bucketName;

    @Bean
    public MinioClient minioClient() {
        return MinioClient.builder()
                .endpoint(endpoint)
                .credentials(accessKey, secretKey)
                .build();
    }
}
```

#### 4.minio工具类

```java
@Component
@Slf4j
public class MinioUtil {
    @Autowired
    private MinioConfig prop;

    @Resource
    private MinioClient minioClient;
    @Autowired
    private CodeService codeService;

    /**
     * 查看存储bucket是否存在
     * @return boolean
     */
    public Boolean bucketExists(String bucketName) {
        Boolean found;
        try {
            found = minioClient.bucketExists(BucketExistsArgs.builder().bucket(bucketName).build());
        } catch (Exception e) {
            e.printStackTrace();
            return false;
        }
        return found;
    }

    /**
     * 创建存储bucket
     * @return Boolean
     */
    public Boolean makeBucket(String bucketName) {
        try {
            minioClient.makeBucket(MakeBucketArgs.builder()
                    .bucket(bucketName)
                    .build());
        } catch (Exception e) {
            e.printStackTrace();
            return false;
        }
        return true;
    }
    /**
     * 删除存储bucket
     * @return Boolean
     */
    public Boolean removeBucket(String bucketName) {
        try {
            minioClient.removeBucket(RemoveBucketArgs.builder()
                    .bucket(bucketName)
                    .build());
        } catch (Exception e) {
            e.printStackTrace();
            return false;
        }
        return true;
    }
    /**
     * 获取全部bucket
     */
    public List<Bucket> getAllBuckets() {
        try {
            List<Bucket> buckets = minioClient.listBuckets();
            return buckets;
        } catch (Exception e) {
            e.printStackTrace();
        }
        return null;
    }



    /**
     * 文件上传
     *
     * @param file 文件
     * @return Boolean
     */
    public String upload(MultipartFile file) {
        String originalFilename = file.getOriginalFilename();
        if (StringUtils.isBlank(originalFilename)){
            throw new RuntimeException();
        }
        String fileName = UuidUtils.generateUuid() + originalFilename.substring(originalFilename.lastIndexOf("."));
        String objectName = CommUtils.getNowDateLongStr("yyyy-MM/dd") + "/" + fileName;
        try {
            PutObjectArgs objectArgs = PutObjectArgs.builder().bucket(prop.getBucketName()).object(objectName)
                    .stream(file.getInputStream(), file.getSize(), -1).contentType(file.getContentType()).build();
            //文件名称相同会覆盖
            minioClient.putObject(objectArgs);
        } catch (Exception e) {
            e.printStackTrace();
            return null;
        }
        return objectName;
    }

    /**
     * 预览图片
     * @param fileName
     * @return
     */
    public String preview(String fileName){
        // 查看文件地址
        GetPresignedObjectUrlArgs build = new GetPresignedObjectUrlArgs().builder().bucket(prop.getBucketName()).object(fileName).method(Method.GET).build();
        try {
            String url = minioClient.getPresignedObjectUrl(build);
            return url;
        } catch (Exception e) {
            e.printStackTrace();
        }
        return null;
    }

    /**
     * 文件下载
     * @param fileName 文件名称
     * @param res response
     * @return Boolean
     */
    public void download(String fileName, HttpServletResponse res) {
        GetObjectArgs objectArgs = GetObjectArgs.builder().bucket(prop.getBucketName())
                .object(fileName).build();
        try (GetObjectResponse response = minioClient.getObject(objectArgs)){
            byte[] buf = new byte[1024];
            int len;
            try (FastByteArrayOutputStream os = new FastByteArrayOutputStream()){
                while ((len=response.read(buf))!=-1){
                    os.write(buf,0,len);
                }
                os.flush();
                byte[] bytes = os.toByteArray();
                res.setCharacterEncoding("utf-8");
                // 设置强制下载不打开
                // res.setContentType("application/force-download");
                res.addHeader("Content-Disposition", "attachment;fileName=" + fileName);
                try (ServletOutputStream stream = res.getOutputStream()){
                    stream.write(bytes);
                    stream.flush();
                }
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    /**
     * 查看文件对象
     * @return 存储bucket内文件对象信息
     */
    public List<Item> listObjects() {
        Iterable<Result<Item>> results = minioClient.listObjects(
                ListObjectsArgs.builder().bucket(prop.getBucketName()).build());
        List<Item> items = new ArrayList<>();
        try {
            for (Result<Item> result : results) {
                items.add(result.get());
            }
        } catch (Exception e) {
            e.printStackTrace();
            return null;
        }
        return items;
    }

    /**
     * 删除
     * @param fileName
     * @return
     * @throws Exception
     */
    public boolean remove(String fileName){
        try {
            minioClient.removeObject( RemoveObjectArgs.builder().bucket(prop.getBucketName()).object(fileName).build());
        }catch (Exception e){
            return false;
        }
        return true;
    }

}
```

#### 5.文件处理接口

```java
@Api(tags = "文件相关接口")
@Slf4j
@RestController
@RequestMapping(value = "product/file")
public class FileController {


    @Autowired
    private MinioUtil minioUtil;
    @Autowired
    private MinioConfig prop;

    @ApiOperation(value = "查看存储bucket是否存在")
    @GetMapping("/bucketExists")
    public R bucketExists(@RequestParam("bucketName") String bucketName) {
        return R.ok().put("bucketName",minioUtil.bucketExists(bucketName));
    }

    @ApiOperation(value = "创建存储bucket")
    @GetMapping("/makeBucket")
    public R makeBucket(String bucketName) {
        return R.ok().put("bucketName",minioUtil.makeBucket(bucketName));
    }

    @ApiOperation(value = "删除存储bucket")
    @GetMapping("/removeBucket")
    public R removeBucket(String bucketName) {
        return R.ok().put("bucketName",minioUtil.removeBucket(bucketName));
    }

    @ApiOperation(value = "获取全部bucket")
    @GetMapping("/getAllBuckets")
    public R getAllBuckets() {
        List<Bucket> allBuckets = minioUtil.getAllBuckets();
        return R.ok().put("allBuckets",allBuckets);
    }

    @ApiOperation(value = "文件上传返回url")
    @PostMapping("/upload")
    public R upload(@RequestParam("file") MultipartFile file) {
        String objectName = minioUtil.upload(file);
        if (null != objectName) {
            return R.ok().put("url",(prop.getEndpoint() + "/" + prop.getBucketName() + "/" + objectName));
        }
        return R.error();
    }

    @ApiOperation(value = "图片/视频预览")
    @GetMapping("/preview")
    public R preview(@RequestParam("fileName") String fileName) {
        return R.ok().put("filleName",minioUtil.preview(fileName));
    }

    @ApiOperation(value = "文件下载")
    @GetMapping("/download")
    public R download(@RequestParam("fileName") String fileName, HttpServletResponse res) {
        minioUtil.download(fileName,res);
        return R.ok();
    }

    @ApiOperation(value = "删除文件", notes = "根据url地址删除文件")
    @PostMapping("/delete")
    public R remove(String url) {
        String objName = url.substring(url.lastIndexOf(prop.getBucketName()+"/") + prop.getBucketName().length()+1);
        minioUtil.remove(objName);
        return R.ok().put("objName",objName);
    }

}
```

## ● docker部署redis

### 1.拉取镜像

```java
docker pull redis
```

### 2.创建Redis配置文件

```java
## 创建目录
mkdir -p /root/data/redis/conf
## 创建文件
touch /root/data/redis/conf/redis.conf
```

### 3.创建容器

```java
docker run \
-d \
--name redis \
-p 6379:6379 \
--restart unless-stopped \
-v /home/redis/data:/data \
-v /home/redis/conf/redis.conf:/etc/redis/redis.conf \
redis-server /etc/redis/redis.conf \
redis:bullseye 
 
# 本次执行命令：
docker run --name redis -p 6379:6379 -v /root/data/redis/data:/data -v /root/data/redis/conf/redis.conf:/etc/redis/redis.conf -d redis:latest redis-server /etc/redis/redis.conf 
```

## ● docker部署ElasticSearch 和Kibana

### 1.创建网络

因为需要使用 Docker 部署 ElasticSearch 和 Kibana ，并且它们相互之间需要进行网络通信，所有首先创建一个虚拟网络，然后在运行容器的时候，加入这个网络即可。

```java
docker network create es-net
```

### 2.拉取镜像

```java
docker pull elasticsearch:8.17.4

docker pull kibana:8.17.4

```

### 3.创建容器

```java
docker run -d \
	--name es \
    -e "ES_JAVA_OPTS=-Xms512m -Xmx512m" \
    -e "discovery.type=single-node" \
    -v /root/data/es-data:/usr/share/elasticsearch/data \
    -v /root/data/es-plugins:/usr/share/elasticsearch/plugins \
    --privileged \
    --network es-net \
    -p 9200:9200 \
    -p 9300:9300 \
elasticsearch:8.17.4


docker run -d \
--name kibana \
-e ELASTICSEARCH_HOSTS=http://es:9200 \
-e "elasticsearch.username=kibana_system" \
-e "elasticsearch.password=123456789" \
--network=es-net \
-p 5601:5601  \
kibana:8.17.4
```

## ● docker部署rabbitMq

### 1.创建容器

```
docker run -d --name rabbitmq --restart always \
  -v /root/data/rabbitmq/data:/var/lib/rabbitmq \
  -e RABBITMQ_DEFAULT_USER=admin \
  -e RABBITMQ_DEFAULT_PASS=admin \
  -p 5672:5672 \
  -p 15672:15672 \
  rabbitmq:3.13.6-management-alpine
```

### 2.访问地址127.0.0.1:15672

账号：admin

密码：admin

# 六、本地部署dify

## 1、获取Dify代码

接下来，我们需要获取Dify的源代码。有两种方法：

### 方法1：使用Git克隆（推荐）

（1）打开Git bash
（2）输入命令：

```java
git clone https://github.com/langgenius/dify
//需连接外网
```

### 方法2：直接下载

（1）访问 https://github.com/langgenius/dify
（2）点击绿色的"Code"按钮，然后选择"Download ZIP"

## 2、启动Dify

现在我们已经有了Dify的代码，接下来要启动它：

（1）进入`docker-compose.yaml`所在文件夹的终端中，运行命令（通常在 dify 目录下的 docker 文件夹中）

```java
docker compose up -d
//这个命令会启动在 docker-compose.yml 中定义的所有服务。
```

## 3、配置Dify

现在Dify已经运行起来了，让我们来配置它：

（1）打开浏览器，访问 http://127.0.0.1/，你会看到Dify的设置页面

（2）创建管理员账户：设置用户名、邮箱和密码（请务必牢记这些信息）

（3）完成之后，正式进入Dify的世界。

## 4、配置模型

​	请注意，安装 Dify 并不等同于下载了 AI 模型。

​	Dify 是一个运行在本地的 Web UI，它允许我们便捷地访问和使用各种大语言模型，但是需要注意的是，下载 Dify 并不等同于下载了这些模型本身，如果希望使用这些大模型，依然需要入场券，也就是需要拿到相应的 API Key，这部分是需要自己额外付费。

​	如何配置API Key呢，在设置页面中，点击「模型供应商」，选择您想使用的供应商（本教程以 Moonshot AI 为例），选择「Moonshot AI」，并点击设置。

​	需要从 Moonshot AI 的官网获取 API Key。访问以下网址：https://platform.moonshot.cn/console/api-keys,注意，你需要提前完成 Moonshot AI 账户的充值,现在我将刚刚创建的API Key输入到之前的框中。

## 5、创建第一个应用

这篇文章里，先不做更复杂的设计，先来完成第一个最简单的Demo应用作为演示。

点击创建空白应用，比如我们想要创建一个智能翻译的助手。

# 七、JAVA常用知识

## 1. Java 的流（Stream）API 来处理分页逻辑

```java
Page<RoleEntity> page = new Page<>(pageNo, pageSize);
List<RoleEntity> collect = list.stream()
                               .skip((pageNo - 1) * pageSize)  // 跳过前 (pageNo - 1) * pageSize 条记录
                               .limit(pageSize)                // 只取当前页的 pageSize 条记录
                               .collect(Collectors.toList());
page.setCurrent(pageNo);
page.setRecords(collect);
page.setTotal(list.size());  // 设置总记录数为原始列表的大小
```

## 2.快速ListMap  ListString

```java
List<Map<String, String>> listMap = list.stream().map(e -> {
            Map<String, String> map = new HashMap<>();
            map.put("id", e.getId());
            map.put("rolename", e.getRolename());
            return map;
        }).collect(Collectors.toList());

List<String> listMap = list.stream().map(RoleEntity::getId).collect(Collectors.toList());
```

## 3.java中EQ、NE、GT、LT、GE、LE分别代表含义

```java
EQ 就是 EQUAL等于 
NE 就是 NOT EQUAL不等于 
GT 就是 GREATER THAN大于　 
LT 就是 LESS THAN小于 
GE 就是 GREATER THAN OR EQUAL 大于等于 
LE 就是 LESS THAN OR EQUAL 小于等于
```

## 4.xml返回格式

```xml
<select id="findUser" resultMap="BaseResultMap">
        select
        <include refid="Base_Column_List"/>
        from users
        where username = #{username}
</select>
<resultMap id="BaseResultMap" type="com.sword.entity.Users">
            <id property="id" column="id" jdbcType="VARCHAR"/>
            <result property="username" column="username" jdbcType="VARCHAR"/>
            <result property="passwordHash" column="password_hash" jdbcType="VARCHAR"/>
            <result property="email" column="email" jdbcType="VARCHAR"/>
            <result property="fullName" column="full_name" jdbcType="VARCHAR"/>
            <result property="avatarUrl" column="avatar_url" jdbcType="VARCHAR"/>
            <result property="bio" column="bio" jdbcType="VARCHAR"/>
            <result property="status" column="status" jdbcType="INTEGER"/>
            <result property="createdAt" column="created_at" jdbcType="TIMESTAMP"/>
            <result property="updatedAt" column="updated_at" jdbcType="TIMESTAMP"/>
            <result property="lastLogin" column="last_login" jdbcType="TIMESTAMP"/>
</resultMap>
```

## 5、23种设计模式



# 八、Mysql常用知识

## 1.find_in_set函数的语法

FIND_IN_SET(str,strlist)

str 要查询的字符串
strlist 字段名 参数以”,”分隔 如 (1,2,6,8)
查询字段(strlist)中包含(str)的结果，返回结果为null或记录

```mysql
select * from treenodes where FIND_IN_SET(id, '1,2,3,4,5');
```

# 九、Redis常用知识

## 1.Windows 下安装

**下载地址：**https://github.com/redis-windows/redis-windows/releases。

```java
//进入redis目录
redis-server.exe  //配置环境变量
redis-server.exe redis.windows.conf
```

切换到 redis 目录下运行:

```
redis-cli.exe -h 127.0.0.1 -p 6379
```

设置键值对:

```
set myKey abc
```

取出键值对:

```
get myKey
```

## 2.Linux 源码安装

**下载地址：**http://redis.io/download，下载最新稳定版本。

本教程使用的最新文档版本为 2.8.17，下载并安装：

```java
# wget http://download.redis.io/releases/redis-6.0.8.tar.gz
# tar -xzvf redis-6.0.8.tar.gz
# cd redis-6.0.8
# make
```

执行完 **make** 命令后，redis-6.0.8 的 **src** 目录下会出现编译后的 redis 服务程序 redis-server，还有用于测试的客户端程序 redis-cli：

下面启动 redis 服务：

```java
# cd src
# ./redis-server
```

注意这种方式启动 redis 使用的是默认配置。也可以通过启动参数告诉 redis 使用指定配置文件使用下面命令启动。

```java
# cd src
# ./redis-server ../redis.conf
```

**redis.conf** 是一个默认的配置文件。我们可以根据需要使用自己的配置文件。

启动 redis 服务进程后，就可以使用测试客户端程序 redis-cli 和 redis 服务交互了。 比如：

```java
# cd src
# ./redis-cli
redis> set foo bar
OK
redis> get foo
"bar"
```

## 3.redis配置

### a.在application.yml的配置

```yml
spring:
  redis:
    host: localhost           # Redis 服务主机
    port: 6379                # Redis 服务端口
    password: yourpassword    # Redis 密码（如果有的话）
    timeout: 2000             # 连接 Redis 的超时时间（毫秒）
    database: 0               # Redis 数据库索引（默认 0）
    jedis:
      pool:
        max-active: 10        # Redis 连接池最大连接数
        max-idle: 5           # Redis 连接池最大空闲连接数
        min-idle: 1           # Redis 连接池最小空闲连接数
        max-wait: 2000        # Redis 连接池最大等待时间（毫秒）
        test-on-borrow: true  # 在从连接池获取连接时，是否进行有效性检查
        test-on-return: true  # 在将连接返回到连接池时，是否进行有效性检查
        test-while-idle: true # 是否启用空闲时的连接有效性检查
    lettuce:
      pool:
        max-active: 10        # Lettuce 连接池最大连接数
        max-idle: 5           # Lettuce 连接池最大空闲连接数
        min-idle: 1           # Lettuce 连接池最小空闲连接数
        max-wait: 2000        # Lettuce 连接池最大等待时间（毫秒）
```

### b. 在application.properties的 配置 

```properties
propertiesCopy Codespring.redis.host=localhost                 # Redis 服务主机
spring.redis.port=6379                      # Redis 服务端口
spring.redis.password=yourpassword          # Redis 密码（如果有）
spring.redis.timeout=2000                   # 连接超时时间（毫秒）
spring.redis.database=0                     # Redis 数据库索引（默认 0）

# Jedis 配置（Redis 连接池）
spring.redis.jedis.pool.max-active=10       # 最大连接数
spring.redis.jedis.pool.max-idle=5          # 最大空闲连接数
spring.redis.jedis.pool.min-idle=1          # 最小空闲连接数
spring.redis.jedis.pool.max-wait=2000       # 最大等待时间（毫秒）
spring.redis.jedis.pool.test-on-borrow=true # 是否测试获取连接时是否有效
spring.redis.jedis.pool.test-on-return=true # 是否测试归还连接时是否有效
spring.redis.jedis.pool.test-while-idle=true# 是否在空闲时测试连接有效性

# Lettuce 配置（Redis 连接池）
spring.redis.lettuce.pool.max-active=10     # 最大连接数
spring.redis.lettuce.pool.max-idle=5        # 最大空闲连接数
spring.redis.lettuce.pool.min-idle=1        # 最小空闲连接数
spring.redis.lettuce.pool.max-wait=2000     # 最大等待时间（毫秒）
```

### c. **添加 Redis 依赖**

在 Spring Boot 中，如果使用 **Lettuce**（默认的 Redis 客户端）或 **Jedis**（另一种客户端），你需要在 `pom.xml` 中添加以下依赖。

#### **Lettuce 客户端（默认）**

Lettuce 是 Spring Boot 默认使用的 Redis 客户端，因此只需添加以下依赖即可：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-data-redis</artifactId>
</dependency>
```

此依赖已经包含了 Lettuce 的相关配置。`spring-boot-starter-data-redis` 是 Spring Boot 提供的启动器，包含了 Redis 操作所需的所有基础设施。

#### **Jedis 客户端**

如果你希望使用 **Jedis** 而不是 Lettuce，首先需要添加以下依赖：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-data-redis</artifactId>
</dependency>
<dependency>
    <groupId>redis.clients</groupId>
    <artifactId>jedis</artifactId>
</dependency>
```

## 4.RedisUtils工具类

```java
package com.citydo.utils;
 
import org.springframework.data.redis.connection.DataType;
import org.springframework.data.redis.core.Cursor;
import org.springframework.data.redis.core.ScanOptions;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.data.redis.core.ZSetOperations.TypedTuple;
 
import java.util.Collection;
import java.util.Date;
import java.util.List;
import java.util.Map;
import java.util.Map.Entry;
import java.util.Set;
import java.util.concurrent.TimeUnit;
 
/**
 * Redis工具类*/
public class RedisUtil {
    private StringRedisTemplate redisTemplate;
 
    public void setRedisTemplate(StringRedisTemplate redisTemplate) {
        this.redisTemplate = redisTemplate;
    }
 
    public StringRedisTemplate getRedisTemplate() {
        return this.redisTemplate;
    }
 
    /** -------------------key相关操作--------------------- */
 
    /**
     * 删除key
     * 
     * @param key
     */
    public void delete(String key) {
        redisTemplate.delete(key);
    }
 
    /**
     * 批量删除key
     * 
     * @param keys
     */
    public void delete(Collection<String> keys) {
        redisTemplate.delete(keys);
    }
 
    /**
     * 序列化key
     * 
     * @param key
     * @return
     */
    public byte[] dump(String key) {
        return redisTemplate.dump(key);
    }
 
    /**
     * 是否存在key
     * 
     * @param key
     * @return
     */
    public Boolean hasKey(String key) {
        return redisTemplate.hasKey(key);
    }
 
    /**
     * 设置过期时间
     * 
     * @param key
     * @param timeout
     * @param unit
     * @return
     */
    public Boolean expire(String key, long timeout, TimeUnit unit) {
        return redisTemplate.expire(key, timeout, unit);
    }
 
    /**
     * 设置过期时间
     * 
     * @param key
     * @param date
     * @return
     */
    public Boolean expireAt(String key, Date date) {
        return redisTemplate.expireAt(key, date);
    }
 
    /**
     * 查找匹配的key
     * 
     * @param pattern
     * @return
     */
    public Set<String> keys(String pattern) {
        return redisTemplate.keys(pattern);
    }
 
    /**
     * 将当前数据库的 key 移动到给定的数据库 db 当中
     * 
     * @param key
     * @param dbIndex
     * @return
     */
    public Boolean move(String key, int dbIndex) {
        return redisTemplate.move(key, dbIndex);
    }
 
    /**
     * 移除 key 的过期时间，key 将持久保持
     * 
     * @param key
     * @return
     */
    public Boolean persist(String key) {
        return redisTemplate.persist(key);
    }
 
    /**
     * 返回 key 的剩余的过期时间
     * 
     * @param key
     * @param unit
     * @return
     */
    public Long getExpire(String key, TimeUnit unit) {
        return redisTemplate.getExpire(key, unit);
    }
 
    /**
     * 返回 key 的剩余的过期时间
     * 
     * @param key
     * @return
     */
    public Long getExpire(String key) {
        return redisTemplate.getExpire(key);
    }
 
    /**
     * 从当前数据库中随机返回一个 key
     * 
     * @return
     */
    public String randomKey() {
        return redisTemplate.randomKey();
    }
 
    /**
     * 修改 key 的名称
     * 
     * @param oldKey
     * @param newKey
     */
    public void rename(String oldKey, String newKey) {
        redisTemplate.rename(oldKey, newKey);
    }
 
    /**
     * 仅当 newkey 不存在时，将 oldKey 改名为 newkey
     * 
     * @param oldKey
     * @param newKey
     * @return
     */
    public Boolean renameIfAbsent(String oldKey, String newKey) {
        return redisTemplate.renameIfAbsent(oldKey, newKey);
    }
 
    /**
     * 返回 key 所储存的值的类型
     * 
     * @param key
     * @return
     */
    public DataType type(String key) {
        return redisTemplate.type(key);
    }
 
    /** -------------------string相关操作--------------------- */
 
    /**
     * 设置指定 key 的值
     * @param key
     * @param value
     */
    public void set(String key, String value) {
        redisTemplate.opsForValue().set(key, value);
    }
 
    /**
     * 获取指定 key 的值
     * @param key
     * @return
     */
    public String get(String key) {
        return redisTemplate.opsForValue().get(key);
    }
 
    /**
     * 返回 key 中字符串值的子字符
     * @param key
     * @param start
     * @param end
     * @return
     */
    public String getRange(String key, long start, long end) {
        return redisTemplate.opsForValue().get(key, start, end);
    }
 
    /**
     * 将给定 key 的值设为 value ，并返回 key 的旧值(old value)
     * 
     * @param key
     * @param value
     * @return
     */
    public String getAndSet(String key, String value) {
        return redisTemplate.opsForValue().getAndSet(key, value);
    }
 
    /**
     * 对 key 所储存的字符串值，获取指定偏移量上的位(bit)
     * 
     * @param key
     * @param offset
     * @return
     */
    public Boolean getBit(String key, long offset) {
        return redisTemplate.opsForValue().getBit(key, offset);
    }
 
    /**
     * 批量获取
     * 
     * @param keys
     * @return
     */
    public List<String> multiGet(Collection<String> keys) {
        return redisTemplate.opsForValue().multiGet(keys);
    }
 
    /**
     * 设置ASCII码, 字符串'a'的ASCII码是97, 转为二进制是'01100001', 此方法是将二进制第offset位值变为value
     * 
     * @param key 位置
     * @param value
     *            值,true为1, false为0
     * @return
     */
    public boolean setBit(String key, long offset, boolean value) {
        return redisTemplate.opsForValue().setBit(key, offset, value);
    }
 
    /**
     * 将值 value 关联到 key ，并将 key 的过期时间设为 timeout
     * 
     * @param key
     * @param value
     * @param timeout
     *            过期时间
     * @param unit
     *            时间单位, 天:TimeUnit.DAYS 小时:TimeUnit.HOURS 分钟:TimeUnit.MINUTES
     *            秒:TimeUnit.SECONDS 毫秒:TimeUnit.MILLISECONDS
     */
    public void setEx(String key, String value, long timeout, TimeUnit unit) {
        redisTemplate.opsForValue().set(key, value, timeout, unit);
    }
 
    /**
     * 只有在 key 不存在时设置 key 的值
     * 
     * @param key
     * @param value
     * @return 之前已经存在返回false,不存在返回true
     */
    public boolean setIfAbsent(String key, String value) {
        return redisTemplate.opsForValue().setIfAbsent(key, value);
    }
 
    /**
     * 用 value 参数覆写给定 key 所储存的字符串值，从偏移量 offset 开始
     * 
     * @param key
     * @param value
     * @param offset
     *            从指定位置开始覆写
     */
    public void setRange(String key, String value, long offset) {
        redisTemplate.opsForValue().set(key, value, offset);
    }
 
    /**
     * 获取字符串的长度
     * 
     * @param key
     * @return
     */
    public Long size(String key) {
        return redisTemplate.opsForValue().size(key);
    }
 
    /**
     * 批量添加
     * 
     * @param maps
     */
    public void multiSet(Map<String, String> maps) {
        redisTemplate.opsForValue().multiSet(maps);
    }
 
    /**
     * 同时设置一个或多个 key-value 对，当且仅当所有给定 key 都不存在
     * 
     * @param maps
     * @return 之前已经存在返回false,不存在返回true
     */
    public boolean multiSetIfAbsent(Map<String, String> maps) {
        return redisTemplate.opsForValue().multiSetIfAbsent(maps);
    }
 
    /**
     * 增加(自增长), 负数则为自减
     * 
     * @param key
     * @return
     */
    public Long incrBy(String key, long increment) {
        return redisTemplate.opsForValue().increment(key, increment);
    }
 
    /**
     * 
     * @param key
     * @return
     */
    public Double incrByFloat(String key, double increment) {
        return redisTemplate.opsForValue().increment(key, increment);
    }
 
    /**
     * 追加到末尾
     * 
     * @param key
     * @param value
     * @return
     */
    public Integer append(String key, String value) {
        return redisTemplate.opsForValue().append(key, value);
    }
 
    /** -------------------hash相关操作------------------------- */
 
    /**
     * 获取存储在哈希表中指定字段的值
     * 
     * @param key
     * @param field
     * @return
     */
    public Object hGet(String key, String field) {
        return redisTemplate.opsForHash().get(key, field);
    }
 
    /**
     * 获取所有给定字段的值
     * 
     * @param key
     * @return
     */
    public Map<Object, Object> hGetAll(String key) {
        return redisTemplate.opsForHash().entries(key);
    }
 
    /**
     * 获取所有给定字段的值
     * 
     * @param key
     * @param fields
     * @return
     */
    public List<Object> hMultiGet(String key, Collection<Object> fields) {
        return redisTemplate.opsForHash().multiGet(key, fields);
    }
 
    public void hPut(String key, String hashKey, String value) {
        redisTemplate.opsForHash().put(key, hashKey, value);
    }
 
    public void hPutAll(String key, Map<String, String> maps) {
        redisTemplate.opsForHash().putAll(key, maps);
    }
 
    /**
     * 仅当hashKey不存在时才设置
     * 
     * @param key
     * @param hashKey
     * @param value
     * @return
     */
    public Boolean hPutIfAbsent(String key, String hashKey, String value) {
        return redisTemplate.opsForHash().putIfAbsent(key, hashKey, value);
    }
 
    /**
     * 删除一个或多个哈希表字段
     * 
     * @param key
     * @param fields
     * @return
     */
    public Long hDelete(String key, Object... fields) {
        return redisTemplate.opsForHash().delete(key, fields);
    }
 
    /**
     * 查看哈希表 key 中，指定的字段是否存在
     * 
     * @param key
     * @param field
     * @return
     */
    public boolean hExists(String key, String field) {
        return redisTemplate.opsForHash().hasKey(key, field);
    }
 
    /**
     * 为哈希表 key 中的指定字段的整数值加上增量 increment
     * 
     * @param key
     * @param field
     * @param increment
     * @return
     */
    public Long hIncrBy(String key, Object field, long increment) {
        return redisTemplate.opsForHash().increment(key, field, increment);
    }
 
    /**
     * 为哈希表 key 中的指定字段的整数值加上增量 increment
     * 
     * @param key
     * @param field
     * @param delta
     * @return
     */
    public Double hIncrByFloat(String key, Object field, double delta) {
        return redisTemplate.opsForHash().increment(key, field, delta);
    }
 
    /**
     * 获取所有哈希表中的字段
     * 
     * @param key
     * @return
     */
    public Set<Object> hKeys(String key) {
        return redisTemplate.opsForHash().keys(key);
    }
 
    /**
     * 获取哈希表中字段的数量
     * 
     * @param key
     * @return
     */
    public Long hSize(String key) {
        return redisTemplate.opsForHash().size(key);
    }
 
    /**
     * 获取哈希表中所有值
     * 
     * @param key
     * @return
     */
    public List<Object> hValues(String key) {
        return redisTemplate.opsForHash().values(key);
    }
 
    /**
     * 迭代哈希表中的键值对
     * 
     * @param key
     * @param options
     * @return
     */
    public Cursor<Entry<Object, Object>> hScan(String key, ScanOptions options) {
        return redisTemplate.opsForHash().scan(key, options);
    }
 
    /** ------------------------list相关操作---------------------------- */
 
    /**
     * 通过索引获取列表中的元素
     * 
     * @param key
     * @param index
     * @return
     */
    public String lIndex(String key, long index) {
        return redisTemplate.opsForList().index(key, index);
    }
 
    /**
     * 获取列表指定范围内的元素
     * 
     * @param key
     * @param start
     *            开始位置, 0是开始位置
     * @param end
     *            结束位置, -1返回所有
     * @return
     */
    public List<String> lRange(String key, long start, long end) {
        return redisTemplate.opsForList().range(key, start, end);
    }
 
    /**
     * 存储在list头部
     * 
     * @param key
     * @param value
     * @return
     */
    public Long lLeftPush(String key, String value) {
        return redisTemplate.opsForList().leftPush(key, value);
    }
 
    /**
     * 
     * @param key
     * @param value
     * @return
     */
    public Long lLeftPushAll(String key, String... value) {
        return redisTemplate.opsForList().leftPushAll(key, value);
    }
 
    /**
     * 
     * @param key
     * @param value
     * @return
     */
    public Long lLeftPushAll(String key, Collection<String> value) {
        return redisTemplate.opsForList().leftPushAll(key, value);
    }
 
    /**
     * 当list存在的时候才加入
     * 
     * @param key
     * @param value
     * @return
     */
    public Long lLeftPushIfPresent(String key, String value) {
        return redisTemplate.opsForList().leftPushIfPresent(key, value);
    }
 
    /**
     * 如果pivot存在,再pivot前面添加
     * 
     * @param key
     * @param pivot
     * @param value
     * @return
     */
    public Long lLeftPush(String key, String pivot, String value) {
        return redisTemplate.opsForList().leftPush(key, pivot, value);
    }
 
    /**
     * 
     * @param key
     * @param value
     * @return
     */
    public Long lRightPush(String key, String value) {
        return redisTemplate.opsForList().rightPush(key, value);
    }
 
    /**
     * 
     * @param key
     * @param value
     * @return
     */
    public Long lRightPushAll(String key, String... value) {
        return redisTemplate.opsForList().rightPushAll(key, value);
    }
 
    /**
     * 
     * @param key
     * @param value
     * @return
     */
    public Long lRightPushAll(String key, Collection<String> value) {
        return redisTemplate.opsForList().rightPushAll(key, value);
    }
 
    /**
     * 为已存在的列表添加值
     * 
     * @param key
     * @param value
     * @return
     */
    public Long lRightPushIfPresent(String key, String value) {
        return redisTemplate.opsForList().rightPushIfPresent(key, value);
    }
 
    /**
     * 在pivot元素的右边添加值
     * 
     * @param key
     * @param pivot
     * @param value
     * @return
     */
    public Long lRightPush(String key, String pivot, String value) {
        return redisTemplate.opsForList().rightPush(key, pivot, value);
    }
 
    /**
     * 通过索引设置列表元素的值
     * 
     * @param key
     * @param index
     *            位置
     * @param value
     */
    public void lSet(String key, long index, String value) {
        redisTemplate.opsForList().set(key, index, value);
    }
 
    /**
     * 移出并获取列表的第一个元素
     * 
     * @param key
     * @return 删除的元素
     */
    public String lLeftPop(String key) {
        return redisTemplate.opsForList().leftPop(key);
    }
 
    /**
     * 移出并获取列表的第一个元素， 如果列表没有元素会阻塞列表直到等待超时或发现可弹出元素为止
     * 
     * @param key
     * @param timeout
     *            等待时间
     * @param unit
     *            时间单位
     * @return
     */
    public String lBLeftPop(String key, long timeout, TimeUnit unit) {
        return redisTemplate.opsForList().leftPop(key, timeout, unit);
    }
 
    /**
     * 移除并获取列表最后一个元素
     * 
     * @param key
     * @return 删除的元素
     */
    public String lRightPop(String key) {
        return redisTemplate.opsForList().rightPop(key);
    }
 
    /**
     * 移出并获取列表的最后一个元素， 如果列表没有元素会阻塞列表直到等待超时或发现可弹出元素为止
     * 
     * @param key
     * @param timeout
     *            等待时间
     * @param unit
     *            时间单位
     * @return
     */
    public String lBRightPop(String key, long timeout, TimeUnit unit) {
        return redisTemplate.opsForList().rightPop(key, timeout, unit);
    }
 
    /**
     * 移除列表的最后一个元素，并将该元素添加到另一个列表并返回
     * 
     * @param sourceKey
     * @param destinationKey
     * @return
     */
    public String lRightPopAndLeftPush(String sourceKey, String destinationKey) {
        return redisTemplate.opsForList().rightPopAndLeftPush(sourceKey,
                destinationKey);
    }
 
    /**
     * 从列表中弹出一个值，将弹出的元素插入到另外一个列表中并返回它； 如果列表没有元素会阻塞列表直到等待超时或发现可弹出元素为止
     * 
     * @param sourceKey
     * @param destinationKey
     * @param timeout
     * @param unit
     * @return
     */
    public String lBRightPopAndLeftPush(String sourceKey, String destinationKey,
            long timeout, TimeUnit unit) {
        return redisTemplate.opsForList().rightPopAndLeftPush(sourceKey,
                destinationKey, timeout, unit);
    }
 
    /**
     * 删除集合中值等于value得元素
     * 
     * @param key
     * @param index
     *            index=0, 删除所有值等于value的元素; index>0, 从头部开始删除第一个值等于value的元素;
     *            index<0, 从尾部开始删除第一个值等于value的元素;
     * @param value
     * @return
     */
    public Long lRemove(String key, long index, String value) {
        return redisTemplate.opsForList().remove(key, index, value);
    }
 
    /**
     * 裁剪list
     * 
     * @param key
     * @param start
     * @param end
     */
    public void lTrim(String key, long start, long end) {
        redisTemplate.opsForList().trim(key, start, end);
    }
 
    /**
     * 获取列表长度
     * 
     * @param key
     * @return
     */
    public Long lLen(String key) {
        return redisTemplate.opsForList().size(key);
    }
 
    /** --------------------set相关操作-------------------------- */
 
    /**
     * set添加元素
     * 
     * @param key
     * @param values
     * @return
     */
    public Long sAdd(String key, String... values) {
        return redisTemplate.opsForSet().add(key, values);
    }
 
    /**
     * set移除元素
     * 
     * @param key
     * @param values
     * @return
     */
    public Long sRemove(String key, Object... values) {
        return redisTemplate.opsForSet().remove(key, values);
    }
 
    /**
     * 移除并返回集合的一个随机元素
     * 
     * @param key
     * @return
     */
    public String sPop(String key) {
        return redisTemplate.opsForSet().pop(key);
    }
 
    /**
     * 将元素value从一个集合移到另一个集合
     * 
     * @param key
     * @param value
     * @param destKey
     * @return
     */
    public Boolean sMove(String key, String value, String destKey) {
        return redisTemplate.opsForSet().move(key, value, destKey);
    }
 
    /**
     * 获取集合的大小
     * 
     * @param key
     * @return
     */
    public Long sSize(String key) {
        return redisTemplate.opsForSet().size(key);
    }
 
    /**
     * 判断集合是否包含value
     * 
     * @param key
     * @param value
     * @return
     */
    public Boolean sIsMember(String key, Object value) {
        return redisTemplate.opsForSet().isMember(key, value);
    }
 
    /**
     * 获取两个集合的交集
     * 
     * @param key
     * @param otherKey
     * @return
     */
    public Set<String> sIntersect(String key, String otherKey) {
        return redisTemplate.opsForSet().intersect(key, otherKey);
    }
 
    /**
     * 获取key集合与多个集合的交集
     * 
     * @param key
     * @param otherKeys
     * @return
     */
    public Set<String> sIntersect(String key, Collection<String> otherKeys) {
        return redisTemplate.opsForSet().intersect(key, otherKeys);
    }
 
    /**
     * key集合与otherKey集合的交集存储到destKey集合中
     * 
     * @param key
     * @param otherKey
     * @param destKey
     * @return
     */
    public Long sIntersectAndStore(String key, String otherKey, String destKey) {
        return redisTemplate.opsForSet().intersectAndStore(key, otherKey,
                destKey);
    }
 
    /**
     * key集合与多个集合的交集存储到destKey集合中
     * 
     * @param key
     * @param otherKeys
     * @param destKey
     * @return
     */
    public Long sIntersectAndStore(String key, Collection<String> otherKeys,
            String destKey) {
        return redisTemplate.opsForSet().intersectAndStore(key, otherKeys,
                destKey);
    }
 
    /**
     * 获取两个集合的并集
     * 
     * @param key
     * @param otherKeys
     * @return
     */
    public Set<String> sUnion(String key, String otherKeys) {
        return redisTemplate.opsForSet().union(key, otherKeys);
    }
 
    /**
     * 获取key集合与多个集合的并集
     * 
     * @param key
     * @param otherKeys
     * @return
     */
    public Set<String> sUnion(String key, Collection<String> otherKeys) {
        return redisTemplate.opsForSet().union(key, otherKeys);
    }
 
    /**
     * key集合与otherKey集合的并集存储到destKey中
     * 
     * @param key
     * @param otherKey
     * @param destKey
     * @return
     */
    public Long sUnionAndStore(String key, String otherKey, String destKey) {
        return redisTemplate.opsForSet().unionAndStore(key, otherKey, destKey);
    }
 
    /**
     * key集合与多个集合的并集存储到destKey中
     * 
     * @param key
     * @param otherKeys
     * @param destKey
     * @return
     */
    public Long sUnionAndStore(String key, Collection<String> otherKeys,
            String destKey) {
        return redisTemplate.opsForSet().unionAndStore(key, otherKeys, destKey);
    }
 
    /**
     * 获取两个集合的差集
     * 
     * @param key
     * @param otherKey
     * @return
     */
    public Set<String> sDifference(String key, String otherKey) {
        return redisTemplate.opsForSet().difference(key, otherKey);
    }
 
    /**
     * 获取key集合与多个集合的差集
     * 
     * @param key
     * @param otherKeys
     * @return
     */
    public Set<String> sDifference(String key, Collection<String> otherKeys) {
        return redisTemplate.opsForSet().difference(key, otherKeys);
    }
 
    /**
     * key集合与otherKey集合的差集存储到destKey中
     * 
     * @param key
     * @param otherKey
     * @param destKey
     * @return
     */
    public Long sDifference(String key, String otherKey, String destKey) {
        return redisTemplate.opsForSet().differenceAndStore(key, otherKey,
                destKey);
    }
 
    /**
     * key集合与多个集合的差集存储到destKey中
     * 
     * @param key
     * @param otherKeys
     * @param destKey
     * @return
     */
    public Long sDifference(String key, Collection<String> otherKeys,
            String destKey) {
        return redisTemplate.opsForSet().differenceAndStore(key, otherKeys,
                destKey);
    }
 
    /**
     * 获取集合所有元素
     * 
     * @param key
     * @return
     */
    public Set<String> setMembers(String key) {
        return redisTemplate.opsForSet().members(key);
    }
 
    /**
     * 随机获取集合中的一个元素
     * 
     * @param key
     * @return
     */
    public String sRandomMember(String key) {
        return redisTemplate.opsForSet().randomMember(key);
    }
 
    /**
     * 随机获取集合中count个元素
     * 
     * @param key
     * @param count
     * @return
     */
    public List<String> sRandomMembers(String key, long count) {
        return redisTemplate.opsForSet().randomMembers(key, count);
    }
 
    /**
     * 随机获取集合中count个元素并且去除重复的
     * 
     * @param key
     * @param count
     * @return
     */
    public Set<String> sDistinctRandomMembers(String key, long count) {
        return redisTemplate.opsForSet().distinctRandomMembers(key, count);
    }
 
    /**
     * 
     * @param key
     * @param options
     * @return
     */
    public Cursor<String> sScan(String key, ScanOptions options) {
        return redisTemplate.opsForSet().scan(key, options);
    }
 
    /**------------------zSet相关操作--------------------------------*/
    
    /**
     * 添加元素,有序集合是按照元素的score值由小到大排列
     * 
     * @param key
     * @param value
     * @param score
     * @return
     */
    public Boolean zAdd(String key, String value, double score) {
        return redisTemplate.opsForZSet().add(key, value, score);
    }
 
    /**
     * 
     * @param key
     * @param values
     * @return
     */
    public Long zAdd(String key, Set<TypedTuple<String>> values) {
        return redisTemplate.opsForZSet().add(key, values);
    }
 
    /**
     * 
     * @param key
     * @param values
     * @return
     */
    public Long zRemove(String key, Object... values) {
        return redisTemplate.opsForZSet().remove(key, values);
    }
 
    /**
     * 增加元素的score值，并返回增加后的值
     * 
     * @param key
     * @param value
     * @param delta
     * @return
     */
    public Double zIncrementScore(String key, String value, double delta) {
        return redisTemplate.opsForZSet().incrementScore(key, value, delta);
    }
 
    /**
     * 返回元素在集合的排名,有序集合是按照元素的score值由小到大排列
     * 
     * @param key
     * @param value
     * @return 0表示第一位
     */
    public Long zRank(String key, Object value) {
        return redisTemplate.opsForZSet().rank(key, value);
    }
 
    /**
     * 返回元素在集合的排名,按元素的score值由大到小排列
     * 
     * @param key
     * @param value
     * @return
     */
    public Long zReverseRank(String key, Object value) {
        return redisTemplate.opsForZSet().reverseRank(key, value);
    }
 
    /**
     * 获取集合的元素, 从小到大排序
     * 
     * @param key
     * @param start
     *            开始位置
     * @param end
     *            结束位置, -1查询所有
     * @return
     */
    public Set<String> zRange(String key, long start, long end) {
        return redisTemplate.opsForZSet().range(key, start, end);
    }
 
    /**
     * 获取集合元素, 并且把score值也获取
     * 
     * @param key
     * @param start
     * @param end
     * @return
     */
    public Set<TypedTuple<String>> zRangeWithScores(String key, long start,
            long end) {
        return redisTemplate.opsForZSet().rangeWithScores(key, start, end);
    }
 
    /**
     * 根据Score值查询集合元素
     * 
     * @param key
     * @param min
     *            最小值
     * @param max
     *            最大值
     * @return
     */
    public Set<String> zRangeByScore(String key, double min, double max) {
        return redisTemplate.opsForZSet().rangeByScore(key, min, max);
    }
 
    /**
     * 根据Score值查询集合元素, 从小到大排序
     * 
     * @param key
     * @param min
     *            最小值
     * @param max
     *            最大值
     * @return
     */
    public Set<TypedTuple<String>> zRangeByScoreWithScores(String key,
            double min, double max) {
        return redisTemplate.opsForZSet().rangeByScoreWithScores(key, min, max);
    }
 
    /**
     * 
     * @param key
     * @param min
     * @param max
     * @param start
     * @param end
     * @return
     */
    public Set<TypedTuple<String>> zRangeByScoreWithScores(String key,
            double min, double max, long start, long end) {
        return redisTemplate.opsForZSet().rangeByScoreWithScores(key, min, max,
                start, end);
    }
 
    /**
     * 获取集合的元素, 从大到小排序
     * 
     * @param key
     * @param start
     * @param end
     * @return
     */
    public Set<String> zReverseRange(String key, long start, long end) {
        return redisTemplate.opsForZSet().reverseRange(key, start, end);
    }
 
    /**
     * 获取集合的元素, 从大到小排序, 并返回score值
     * 
     * @param key
     * @param start
     * @param end
     * @return
     */
    public Set<TypedTuple<String>> zReverseRangeWithScores(String key,
            long start, long end) {
        return redisTemplate.opsForZSet().reverseRangeWithScores(key, start,
                end);
    }
 
    /**
     * 根据Score值查询集合元素, 从大到小排序
     * 
     * @param key
     * @param min
     * @param max
     * @return
     */
    public Set<String> zReverseRangeByScore(String key, double min,
            double max) {
        return redisTemplate.opsForZSet().reverseRangeByScore(key, min, max);
    }
 
    /**
     * 根据Score值查询集合元素, 从大到小排序
     * 
     * @param key
     * @param min
     * @param max
     * @return
     */
    public Set<TypedTuple<String>> zReverseRangeByScoreWithScores(
            String key, double min, double max) {
        return redisTemplate.opsForZSet().reverseRangeByScoreWithScores(key,
                min, max);
    }
 
    /**
     * 
     * @param key
     * @param min
     * @param max
     * @param start
     * @param end
     * @return
     */
    public Set<String> zReverseRangeByScore(String key, double min,
            double max, long start, long end) {
        return redisTemplate.opsForZSet().reverseRangeByScore(key, min, max,
                start, end);
    }
 
    /**
     * 根据score值获取集合元素数量
     * 
     * @param key
     * @param min
     * @param max
     * @return
     */
    public Long zCount(String key, double min, double max) {
        return redisTemplate.opsForZSet().count(key, min, max);
    }
 
    /**
     * 获取集合大小
     * 
     * @param key
     * @return
     */
    public Long zSize(String key) {
        return redisTemplate.opsForZSet().size(key);
    }
 
    /**
     * 获取集合大小
     * 
     * @param key
     * @return
     */
    public Long zZCard(String key) {
        return redisTemplate.opsForZSet().zCard(key);
    }
 
    /**
     * 获取集合中value元素的score值
     * 
     * @param key
     * @param value
     * @return
     */
    public Double zScore(String key, Object value) {
        return redisTemplate.opsForZSet().score(key, value);
    }
 
    /**
     * 移除指定索引位置的成员
     * 
     * @param key
     * @param start
     * @param end
     * @return
     */
    public Long zRemoveRange(String key, long start, long end) {
        return redisTemplate.opsForZSet().removeRange(key, start, end);
    }
 
    /**
     * 根据指定的score值的范围来移除成员
     * 
     * @param key
     * @param min
     * @param max
     * @return
     */
    public Long zRemoveRangeByScore(String key, double min, double max) {
        return redisTemplate.opsForZSet().removeRangeByScore(key, min, max);
    }
 
    /**
     * 获取key和otherKey的并集并存储在destKey中
     * 
     * @param key
     * @param otherKey
     * @param destKey
     * @return
     */
    public Long zUnionAndStore(String key, String otherKey, String destKey) {
        return redisTemplate.opsForZSet().unionAndStore(key, otherKey, destKey);
    }
 
    /**
     * 
     * @param key
     * @param otherKeys
     * @param destKey
     * @return
     */
    public Long zUnionAndStore(String key, Collection<String> otherKeys,
            String destKey) {
        return redisTemplate.opsForZSet()
                .unionAndStore(key, otherKeys, destKey);
    }
 
    /**
     * 交集
     * 
     * @param key
     * @param otherKey
     * @param destKey
     * @return
     */
    public Long zIntersectAndStore(String key, String otherKey,
            String destKey) {
        return redisTemplate.opsForZSet().intersectAndStore(key, otherKey,
                destKey);
    }
 
    /**
     * 交集
     * 
     * @param key
     * @param otherKeys
     * @param destKey
     * @return
     */
    public Long zIntersectAndStore(String key, Collection<String> otherKeys,
            String destKey) {
        return redisTemplate.opsForZSet().intersectAndStore(key, otherKeys,
                destKey);
    }
 
    /**
     * 匹配获取键值对，ScanOptions.NONE为获取全部键值对；ScanOptions.scanOptions().match("C").build()匹配获取键位map1的键值对,不能模糊匹配。
     * @param key
     * @param options
     * @return
     */
    public Cursor<TypedTuple<String>> zScan(String key, ScanOptions options) {
        return redisTemplate.opsForZSet().scan(key, options);
    }
}
```

# 十、WebSocket

## 1.依赖

```xml
<dependency>
     <groupId>javax.websocket</groupId>
     <artifactId>javax.websocket-api</artifactId>
     <version>1.1</version>
</dependency>
<dependency>
     <groupId>org.springframework.boot</groupId>
     <artifactId>spring-boot-starter-websocket</artifactId>
</dependency>
<dependency>
     <groupId>com.alibaba</groupId>
     <artifactId>fastjson</artifactId>
     <version>1.2.66</version>
</dependency>
```

## 2.配置

```java
@Configuration
public class WebSocketConfig{
    @Bean
    public ServerEndpointExporter serverEndpointExporter() {
        return new ServerEndpointExporter();
    }
    @Bean
    public ServletServerContainerFactoryBean servletServerContainerFactoryBean() {
        ServletServerContainerFactoryBean container = new ServletServerContainerFactoryBean();
        //文本缓冲器
        container.setMaxTextMessageBufferSize(8192);
        container.setMaxBinaryMessageBufferSize(8192);
        return container;
    }
}
```

```java
public class GetHttpSessionConfig extends ServerEndpointConfig.Configurator {
    @Override
    public void modifyHandshake(ServerEndpointConfig sec, HandshakeRequest request, HandshakeResponse response) {
        //获取HttpSession
        HttpSession httpSession = (HttpSession) request.getHttpSession();
        //将HttpSession对象保存到ServerEndpointConfig中
        sec.getUserProperties().put(HttpSession.class.getName(), httpSession);
    }
}
```

```java
@ServerEndpoint(value = "/common", configurator = GetHttpSessionConfig.class)
@Component
public class CommonEndpoint {
    private static final Map<String, Session> onlineUserMap = new HashMap<>();
    private HttpSession httpSession;
    @OnOpen
    public void onOpen( Session session, EndpointConfig config) throws IOException {
        //将Session对象保存到Map中
        this.httpSession = (HttpSession) config.getUserProperties().get(HttpSession.class.getName());
        String userName = (String) this.httpSession.getAttribute("userName");
        onlineUserMap.put(userName, session);
        //发送在线用户列表，广播
        String message = MessageUtils.getMessage(true, null, getFriends());
        broadcastAllUsers(message);
        System.out.println("WebSocket 连接已经建立。");
    }
    public Set<String> getFriends() {
        Set<String> strings = onlineUserMap.keySet();
        return strings;
    }
    public void broadcastAllUsers(String message) throws IOException {
        for (Map.Entry<String, Session> stringSessionEntry : onlineUserMap.entrySet()) {
            Session value = stringSessionEntry.getValue();
            value.getBasicRemote().sendText(message);
        }
    }
    @OnMessage
    public void onMessage(String message) throws IOException {
        if (StringUtils.isBlank(message)) {
            return;
        }
        //解析消息
        Message msg = JSON.parseObject(message, Message.class);
        String toName = msg.getToName();
        String mess = msg.getMessage();
        //发送给指定用户
        Session session = onlineUserMap.get(toName);
        String userName = (String) this.httpSession.getAttribute("userName");
        String msg1 = MessageUtils.getMessage(false, userName, mess);
        session.getBasicRemote().sendText(msg1);

        System.out.println("收到客户端消息：" + message);
        session.getBasicRemote().sendText("服务器收到消息：" + message);
    }
    @OnClose
    public void onClose(Session session) throws IOException {
        String userName = (String) this.httpSession.getAttribute("userName");
        if (onlineUserMap.containsKey(userName)) {
            onlineUserMap.remove(userName, session);
        }
        String message = MessageUtils.getMessage(true, null, getFriends());
        broadcastAllUsers(message);
        System.out.println("WebSocket 连接已经关闭。");
    }
    @OnError
    public void onError(Throwable t) {
        System.out.println("WebSocket 连接出现错误：" + t.getMessage());
    }
}
```

```java
public class MessageUtils {
    public static String getMessage(boolean isSystemMessage,String fromName, Object message) {
        ResultMessage result = new ResultMessage();
        result.setSystem(isSystemMessage);
        result.setMessage(message);
        if(fromName != null) {
            result.setFromName(fromName);
        }
        return JSON.toJSONString(result);
    }
}
```

```java
@Data
public class Message {
    private String toName;
    private String message;
}
```

# 十一、Nginx

## 配置：

```
https://www.cnblogs.com/54chensongxia/p/12938929.html
```

```json
######Nginx配置文件nginx.conf中文详解#####

#定义Nginx运行的用户和用户组
user www www;

#nginx进程数，建议设置为等于CPU总核心数。
worker_processes 8;
 
#全局错误日志定义类型，[ debug | info | notice | warn | error | crit ]
error_log /usr/local/nginx/logs/error.log info;

#进程pid文件
pid /usr/local/nginx/logs/nginx.pid;

#指定进程可以打开的最大描述符：数目
#工作模式与连接数上限
#这个指令是指当一个nginx进程打开的最多文件描述符数目，理论值应该是最多打开文件数（ulimit -n）与nginx进程数相除，但是nginx分配请求并不是那么均匀，所以最好与ulimit -n 的值保持一致。
#现在在linux 2.6内核下开启文件打开数为65535，worker_rlimit_nofile就相应应该填写65535。
#这是因为nginx调度时分配请求到进程并不是那么的均衡，所以假如填写10240，总并发量达到3-4万时就有进程可能超过10240了，这时会返回502错误。
worker_rlimit_nofile 65535;


events
{
    #参考事件模型，use [ kqueue | rtsig | epoll | /dev/poll | select | poll ]; epoll模型
    #是Linux 2.6以上版本内核中的高性能网络I/O模型，linux建议epoll，如果跑在FreeBSD上面，就用kqueue模型。
    #补充说明：
    #与apache相类，nginx针对不同的操作系统，有不同的事件模型
    #A）标准事件模型
    #Select、poll属于标准事件模型，如果当前系统不存在更有效的方法，nginx会选择select或poll
    #B）高效事件模型
    #Kqueue：使用于FreeBSD 4.1+, OpenBSD 2.9+, NetBSD 2.0 和 MacOS X.使用双处理器的MacOS X系统使用kqueue可能会造成内核崩溃。
    #Epoll：使用于Linux内核2.6版本及以后的系统。
    #/dev/poll：使用于Solaris 7 11/99+，HP/UX 11.22+ (eventport)，IRIX 6.5.15+ 和 Tru64 UNIX 5.1A+。
    #Eventport：使用于Solaris 10。 为了防止出现内核崩溃的问题， 有必要安装安全补丁。
    use epoll;

    #单个进程最大连接数（最大连接数=连接数*进程数）
    #根据硬件调整，和前面工作进程配合起来用，尽量大，但是别把cpu跑到100%就行。每个进程允许的最多连接数，理论上每台nginx服务器的最大连接数为。
    worker_connections 65535;

    #keepalive超时时间。
    keepalive_timeout 60;

    #客户端请求头部的缓冲区大小。这个可以根据你的系统分页大小来设置，一般一个请求头的大小不会超过1k，不过由于一般系统分页都要大于1k，所以这里设置为分页大小。
    #分页大小可以用命令getconf PAGESIZE 取得。
    #[root@web001 ~]# getconf PAGESIZE
    #4096
    #但也有client_header_buffer_size超过4k的情况，但是client_header_buffer_size该值必须设置为“系统分页大小”的整倍数。
    client_header_buffer_size 4k;

    #这个将为打开文件指定缓存，默认是没有启用的，max指定缓存数量，建议和打开文件数一致，inactive是指经过多长时间文件没被请求后删除缓存。
    open_file_cache max=65535 inactive=60s;

    #这个是指多长时间检查一次缓存的有效信息。
    #语法:open_file_cache_valid time 默认值:open_file_cache_valid 60 使用字段:http, server, location 这个指令指定了何时需要检查open_file_cache中缓存项目的有效信息.
    open_file_cache_valid 80s;

    #open_file_cache指令中的inactive参数时间内文件的最少使用次数，如果超过这个数字，文件描述符一直是在缓存中打开的，如上例，如果有一个文件在inactive时间内一次没被使用，它将被移除。
    #语法:open_file_cache_min_uses number 默认值:open_file_cache_min_uses 1 使用字段:http, server, location  这个指令指定了在open_file_cache指令无效的参数中一定的时间范围内可以使用的最小文件数,如果使用更大的值,文件描述符在cache中总是打开状态.
    open_file_cache_min_uses 1;
    
    #语法:open_file_cache_errors on | off 默认值:open_file_cache_errors off 使用字段:http, server, location 这个指令指定是否在搜索一个文件时记录cache错误.
    open_file_cache_errors on;
}
 
 
 
#设定http服务器，利用它的反向代理功能提供负载均衡支持
http
{
    #文件扩展名与文件类型映射表
    include mime.types;

    #默认文件类型
    default_type application/octet-stream;

    #默认编码
    #charset utf-8;

    #服务器名字的hash表大小
    #保存服务器名字的hash表是由指令server_names_hash_max_size 和server_names_hash_bucket_size所控制的。参数hash bucket size总是等于hash表的大小，并且是一路处理器缓存大小的倍数。在减少了在内存中的存取次数后，使在处理器中加速查找hash表键值成为可能。如果hash bucket size等于一路处理器缓存的大小，那么在查找键的时候，最坏的情况下在内存中查找的次数为2。第一次是确定存储单元的地址，第二次是在存储单元中查找键 值。因此，如果Nginx给出需要增大hash max size 或 hash bucket size的提示，那么首要的是增大前一个参数的大小.
    server_names_hash_bucket_size 128;

    #客户端请求头部的缓冲区大小。这个可以根据你的系统分页大小来设置，一般一个请求的头部大小不会超过1k，不过由于一般系统分页都要大于1k，所以这里设置为分页大小。分页大小可以用命令getconf PAGESIZE取得。
    client_header_buffer_size 32k;

    #客户请求头缓冲大小。nginx默认会用client_header_buffer_size这个buffer来读取header值，如果header过大，它会使用large_client_header_buffers来读取。
    large_client_header_buffers 4 64k;

    #设定通过nginx上传文件的大小
    client_max_body_size 8m;

    #开启高效文件传输模式，sendfile指令指定nginx是否调用sendfile函数来输出文件，对于普通应用设为 on，如果用来进行下载等应用磁盘IO重负载应用，可设置为off，以平衡磁盘与网络I/O处理速度，降低系统的负载。注意：如果图片显示不正常把这个改成off。
    #sendfile指令指定 nginx 是否调用sendfile 函数（zero copy 方式）来输出文件，对于普通应用，必须设为on。如果用来进行下载等应用磁盘IO重负载应用，可设置为off，以平衡磁盘与网络IO处理速度，降低系统uptime。
    sendfile on;

    #开启目录列表访问，合适下载服务器，默认关闭。
    autoindex on;

    #此选项允许或禁止使用socke的TCP_CORK的选项，此选项仅在使用sendfile的时候使用
    tcp_nopush on;
     
    tcp_nodelay on;

    #长连接超时时间，单位是秒
    keepalive_timeout 120;

    #FastCGI相关参数是为了改善网站的性能：减少资源占用，提高访问速度。下面参数看字面意思都能理解。
    fastcgi_connect_timeout 300;
    fastcgi_send_timeout 300;
    fastcgi_read_timeout 300;
    fastcgi_buffer_size 64k;
    fastcgi_buffers 4 64k;
    fastcgi_busy_buffers_size 128k;
    fastcgi_temp_file_write_size 128k;

    #gzip模块设置
    gzip on; #开启gzip压缩输出
    gzip_min_length 1k;    #最小压缩文件大小
    gzip_buffers 4 16k;    #压缩缓冲区
    gzip_http_version 1.0;    #压缩版本（默认1.1，前端如果是squid2.5请使用1.0）
    gzip_comp_level 2;    #压缩等级
    gzip_types text/plain application/x-javascript text/css application/xml;    #压缩类型，默认就已经包含textml，所以下面就不用再写了，写上去也不会有问题，但是会有一个warn。
    gzip_vary on;

    #开启限制IP连接数的时候需要使用
    #limit_zone crawler $binary_remote_addr 10m;



    #负载均衡配置
    upstream jh.w3cschool.cn {
     
        #upstream的负载均衡，weight是权重，可以根据机器配置定义权重。weigth参数表示权值，权值越高被分配到的几率越大。
        server 192.168.80.121:80 weight=3;
        server 192.168.80.122:80 weight=2;
        server 192.168.80.123:80 weight=3;

        #nginx的upstream目前支持4种方式的分配
        #1、轮询（默认）
        #每个请求按时间顺序逐一分配到不同的后端服务器，如果后端服务器down掉，能自动剔除。
        #2、weight
        #指定轮询几率，weight和访问比率成正比，用于后端服务器性能不均的情况。
        #例如：
        #upstream bakend {
        #    server 192.168.0.14 weight=10;
        #    server 192.168.0.15 weight=10;
        #}
        #2、ip_hash
        #每个请求按访问ip的hash结果分配，这样每个访客固定访问一个后端服务器，可以解决session的问题。
        #例如：
        #upstream bakend {
        #    ip_hash;
        #    server 192.168.0.14:88;
        #    server 192.168.0.15:80;
        #}
        #3、fair（第三方）
        #按后端服务器的响应时间来分配请求，响应时间短的优先分配。
        #upstream backend {
        #    server server1;
        #    server server2;
        #    fair;
        #}
        #4、url_hash（第三方）
        #按访问url的hash结果来分配请求，使每个url定向到同一个后端服务器，后端服务器为缓存时比较有效。
        #例：在upstream中加入hash语句，server语句中不能写入weight等其他的参数，hash_method是使用的hash算法
        #upstream backend {
        #    server squid1:3128;
        #    server squid2:3128;
        #    hash $request_uri;
        #    hash_method crc32;
        #}

        #tips:
        #upstream bakend{#定义负载均衡设备的Ip及设备状态}{
        #    ip_hash;
        #    server 127.0.0.1:9090 down;
        #    server 127.0.0.1:8080 weight=2;
        #    server 127.0.0.1:6060;
        #    server 127.0.0.1:7070 backup;
        #}
        #在需要使用负载均衡的server中增加 proxy_pass http://bakend/;

        #每个设备的状态设置为:
        #1.down表示单前的server暂时不参与负载
        #2.weight为weight越大，负载的权重就越大。
        #3.max_fails：允许请求失败的次数默认为1.当超过最大次数时，返回proxy_next_upstream模块定义的错误
        #4.fail_timeout:max_fails次失败后，暂停的时间。
        #5.backup： 其它所有的非backup机器down或者忙的时候，请求backup机器。所以这台机器压力会最轻。

        #nginx支持同时设置多组的负载均衡，用来给不用的server来使用。
        #client_body_in_file_only设置为On 可以讲client post过来的数据记录到文件中用来做debug
        #client_body_temp_path设置记录文件的目录 可以设置最多3层目录
        #location对URL进行匹配.可以进行重定向或者进行新的代理 负载均衡
    }
     
     
     
    #虚拟主机的配置
    server
    {
        #监听端口
        listen 80;

        #域名可以有多个，用空格隔开
        server_name www.w3cschool.cn w3cschool.cn;
        index index.html index.htm index.php;
        root /data/www/w3cschool;

        #对******进行负载均衡
        location ~ .*.(php|php5)?$
        {
            fastcgi_pass 127.0.0.1:9000;
            fastcgi_index index.php;
            include fastcgi.conf;
        }
         
        #图片缓存时间设置
        location ~ .*.(gif|jpg|jpeg|png|bmp|swf)$
        {
            expires 10d;
        }
         
        #JS和CSS缓存时间设置
        location ~ .*.(js|css)?$
        {
            expires 1h;
        }
         
        #日志格式设定
        #$remote_addr与$http_x_forwarded_for用以记录客户端的ip地址；
        #$remote_user：用来记录客户端用户名称；
        #$time_local： 用来记录访问时间与时区；
        #$request： 用来记录请求的url与http协议；
        #$status： 用来记录请求状态；成功是200，
        #$body_bytes_sent ：记录发送给客户端文件主体内容大小；
        #$http_referer：用来记录从那个页面链接访问过来的；
        #$http_user_agent：记录客户浏览器的相关信息；
        #通常web服务器放在反向代理的后面，这样就不能获取到客户的IP地址了，通过$remote_add拿到的IP地址是反向代理服务器的iP地址。反向代理服务器在转发请求的http头信息中，可以增加x_forwarded_for信息，用以记录原有客户端的IP地址和原来客户端的请求的服务器地址。
        log_format access '$remote_addr - $remote_user [$time_local] "$request" '
        '$status $body_bytes_sent "$http_referer" '
        '"$http_user_agent" $http_x_forwarded_for';
         
        #定义本虚拟主机的访问日志
        access_log  /usr/local/nginx/logs/host.access.log  main;
        access_log  /usr/local/nginx/logs/host.access.404.log  log404;
         
        #对 "/" 启用反向代理
        location / {
            proxy_pass http://127.0.0.1:88;
            proxy_redirect off;
            proxy_set_header X-Real-IP $remote_addr;
             
            #后端的Web服务器可以通过X-Forwarded-For获取用户真实IP
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
             
            #以下是一些反向代理的配置，可选。
            proxy_set_header Host $host;

            #允许客户端请求的最大单文件字节数
            client_max_body_size 10m;

            #缓冲区代理缓冲用户端请求的最大字节数，
            #如果把它设置为比较大的数值，例如256k，那么，无论使用firefox还是IE浏览器，来提交任意小于256k的图片，都很正常。如果注释该指令，使用默认的client_body_buffer_size设置，也就是操作系统页面大小的两倍，8k或者16k，问题就出现了。
            #无论使用firefox4.0还是IE8.0，提交一个比较大，200k左右的图片，都返回500 Internal Server Error错误
            client_body_buffer_size 128k;

            #表示使nginx阻止HTTP应答代码为400或者更高的应答。
            proxy_intercept_errors on;

            #后端服务器连接的超时时间_发起握手等候响应超时时间
            #nginx跟后端服务器连接超时时间(代理连接超时)
            proxy_connect_timeout 90;

            #后端服务器数据回传时间(代理发送超时)
            #后端服务器数据回传时间_就是在规定时间之内后端服务器必须传完所有的数据
            proxy_send_timeout 90;

            #连接成功后，后端服务器响应时间(代理接收超时)
            #连接成功后_等候后端服务器响应时间_其实已经进入后端的排队之中等候处理（也可以说是后端服务器处理请求的时间）
            proxy_read_timeout 90;

            #设置代理服务器（nginx）保存用户头信息的缓冲区大小
            #设置从被代理服务器读取的第一部分应答的缓冲区大小，通常情况下这部分应答中包含一个小的应答头，默认情况下这个值的大小为指令proxy_buffers中指定的一个缓冲区的大小，不过可以将其设置为更小
            proxy_buffer_size 4k;

            #proxy_buffers缓冲区，网页平均在32k以下的设置
            #设置用于读取应答（来自被代理服务器）的缓冲区数目和大小，默认情况也为分页大小，根据操作系统的不同可能是4k或者8k
            proxy_buffers 4 32k;

            #高负荷下缓冲大小（proxy_buffers*2）
            proxy_busy_buffers_size 64k;

            #设置在写入proxy_temp_path时数据的大小，预防一个工作进程在传递文件时阻塞太长
            #设定缓存文件夹大小，大于这个值，将从upstream服务器传
            proxy_temp_file_write_size 64k;
        }
         
         
        #设定查看Nginx状态的地址
        location /NginxStatus {
            stub_status on;
            access_log on;
            auth_basic "NginxStatus";
            auth_basic_user_file confpasswd;
            #htpasswd文件的内容可以用apache提供的htpasswd工具来产生。
        }
         
        #本地动静分离反向代理配置
        #所有jsp的页面均交由tomcat或resin处理
        location ~ .(jsp|jspx|do)?$ {
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_pass http://127.0.0.1:8080;
        }
         
        #所有静态文件由nginx直接读取不经过tomcat或resin
        location ~ .*.(htm|html|gif|jpg|jpeg|png|bmp|swf|ioc|rar|zip|txt|flv|mid|doc|ppt|
        pdf|xls|mp3|wma)$
        {
            expires 15d; 
        }
         
        location ~ .*.(js|css)?$
        {
            expires 1h;
        }
    }
}
######Nginx配置文件nginx.conf中文详解#####

```

