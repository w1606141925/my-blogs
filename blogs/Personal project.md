# 一、夸克自动转存

```json
原版：
https://github.com/Cp0204/quark-auto-save
二开版本：内容较丰富
https://github.com/x1ao4/quark-auto-save-x
```

## 1、拉取镜像

```
docker pull registry.cn-shenzhen.aliyuncs.com/cp0204/quark-auto-save:latest

docker pull x1ao4/quark-auto-save-x:latest
```

## 2、启动镜像

```json

//原版
docker run -d --name quark-auto-save -p 5006:5005 -e WEBUI_USERNAME=admin -e WEBUI_PASSWORD=admin123 -v /root/quark-auto-save/config:/app/config -v /root/quark-auto-save/media:/media --restart unless-stopped registry.cn-shenzhen.aliyuncs.com/cp0204/quark-auto-save:latest

//二开版本
docker run -d --name quark-auto-save-x -p 5005:5005 -v /root/quark-auto-save-x/config:/app/config -v /root:/media --restart unless-stopped x1ao4/quark-auto-save-x:latest

//docker-compose -二开
services:
  quark-auto-save-x:
    image: x1ao4/quark-auto-save-x:latest
    container_name: quark-auto-save-x
    ports:
      - 5005:5005
    volumes:
      - /data/service/quark-auto-save-x/config:/app/config
      - /data/service/quark-auto-save-x/media:/media # 可选，插件 alist_strm_gen 生成 strm 使用
    restart: unless-stopped
```

## 3、管理地址：[http://yourhost:5005](http://yourhost:5005/)

```json
可进入映射的配置文件中查看用户名密码。quark_config.json中
"webui": {
    "username": "admin",
    "password": "admin"
  },
账号：admin
密码：admin123
```

### 一键更新

```json
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock containrrr/watchtower -cR quark-auto-save
```

### 配置

```json
打开夸克；获取cookie
```

# 二、openList部署

## 1、官方文档

```json
https://doc.oplist.org.cn/ecosystem
```

## 2、下载地址

```json

docker run -d --restart=unless-stopped -v /root/openlist:/opt/openlist/data -p 5244:5244 -e PUID=0 -e PGID=0 -e UMASK=022 --name="openlist" openlistteam/openlist:latest


# docker-compose.yml
services:
  openlist:
    image: openlistteam/openlist:latest
    container_name: openlist
    user: 0:0 # Please replace `0:0` with the actual user ID and group ID you want to use to run OpenList.
    volumes:
      - /data/service/openList/data:/opt/openlist/data
    ports:
      - 5244:5244
    environment:
      - UMASK=022
    restart: unless-stopped

```

## 3、运行

##### 1、解压文件并进入文件夹；

##### 2、运行CMD，并输入`.\alist.exe server`，运行程序；

**注：** `start server@0.0.0.0:5244` 的输出，之后没有报错，说明操作成功，最后也可以看到初始密码，保存。

- 在浏览器中输入本地地址，加alist端口号。

- ```
  127.0.0.1:5244
  ```

##### 3.重新设置账号密码。

## 4、添加云盘-存储

## 5、设置开启自启脚本

```json
Set ws = CreateObject("Wscript.Shell") 
ws.run "cmd /c .\alist.exe server",vbhide
```

创建快捷方式.vbs

##### win+R输入shell:startup，将快捷方式.vbs放进去

## 6、PotPlayer挂载Alist

在Alist-管理-用户-编辑-开启WebDav权限

```json
WEBDAV

127.0.0.1/dav 5244

admin

admin123
```

# 三、部署sub-store

## 1、地址

```json
https://github.com/sub-store-org/Sub-Store
```

## 2、容器地址

```json
docker run -it -d \
--restart=always \
-e "SUB_STORE_CRON=55 23 * * *" \
-e SUB_STORE_FRONTEND_BACKEND_PATH=/taec2VmpMcQewBEcNHfh \
-p 3001:3001 \
-v /root/substore:/opt/app/data \
--name sub-store \
xream/sub-store

docker run -it -d --restart=always -e "SUB_STORE_BACKEND_SYNC_CRON=55 23 * * *" -e SUB_STORE_FRONTEND_BACKEND_PATH=/taec2VmpMcQewBEcNHfh -p 127.0.0.1:3001:3001 -v /root/sub-store-data:/opt/app/data --name sub-store xream/sub-store:http-meta



services:
  sub-store:
    stdin_open: true
    tty: true
    restart: always
    environment:
      - SUB_STORE_BACKEND_SYNC_CRON=55 23 * * *
      - SUB_STORE_FRONTEND_BACKEND_PATH=/taec2VmpMcQewBEcNHfh
    ports:
      - 3001:3001
    volumes:
      - /data/service/sub-store-data:/opt/app/data
    container_name: sub-store
    image: xream/sub-store:http-meta
networks: {}



http://123.57.14.102:3001?api=http://123.57.14.102:3001/taec2VmpMcQewBEcNHfh
```

## 3、配置

a.将订阅添加到远程订阅中、然后将所有单个订阅组合成一个新的订阅，可选择节点去重。

b.文件覆写clash。文件中选择Mihomo配置，选择组合订阅名称，脚本操作选择连接。

```
https://proxy.api.030101.xyz/https://raw.githubusercontent.com/mihomo-party-org/override-hub/refs/heads/main/yaml/ACL4SSR_Online_Full_WithIcon.yaml
```

### 节点测速脚本

```json
链接
https://raw.githubusercontent.com/xream/scripts/main/surge/modules/sub-store-scripts/check/http_meta_availability.js#cache=true&concurrency=10&http_meta_host=127.0.0.1&http_meta_port=9876&http_meta_protocol=http&http_meta_proxy_timeout=10000&http_meta_start_delay=3000&keep_incompatible=true&retries=1&retry_delay=1000&show_latency=true&status=204&timeout=1000&url=http%3A%2F%2Fconnectivitycheck.platform.hicloud.com%2Fgenerate_204

cache=true为开启缓存
```

### 节点排序脚本

```json
function operator(proxies) {
  const withLatency = proxies.filter(p => p._latency !== undefined)
  const withoutLatency = proxies.filter(p => p._latency === undefined)

  withLatency.sort((a, b) => Number(a._latency) - Number(b._latency))

  return [...withLatency, ...withoutLatency]
}
```

### 节点筛选脚本

```json
function operator(proxies) {
  const topn = 30; // 你想筛选前 多少 个节点

  return proxies.slice(0, topn);
}
```



# 四、部署subconverter-rs--有问题

```
https://leafy-frangollo-61d72d.netlify.app/links        ----老王的订阅获取点
```

## 1、地址

```json
https://github.com/lonelam/subconverter-rs
```

## 2、容器地址-一键部署rs/wasm版前后端

```json
curl -sSL https://raw.githubusercontent.com/lonelam/subconverter-rs/main/scripts/setup_and_run_subconverter.sh | bash
```

```json
docker pull lonelam/subconverter-rs
docker run -d -p 25500:25500 lonelam/subconverter-rs
```

# 五、部署V2rayA

## 1、地址

```json
https://v2raya.org/docs/prologue/installation/docker/
```

## 2、容器地址

```json
docker run -d \
  --name v2raya \
  --restart always \
  -e V2RAYA_V2RAY_BIN=/usr/local/bin/v2ray \
  -e V2RAYA_LOG_FILE=/tmp/v2raya.log \
  -p 2017:2017 \
  -p 20170-20172:20170-20172 \
  -v /data/service/v2ray/v2raya:/etc/v2raya \
  mzz2017/v2raya
```

```json
version: '3.8' 
services:
  v2raya:
    image: mzz2017/v2raya
    restart: always
    container_name: v2raya
    network_mode: host 
    privileged: true
	environment:
      - V2RAYA_V2RAY_BIN=/usr/local/bin/v2ray
      - V2RAYA_LOG_FILE=/tmp/v2raya.log
    cap_add:  
      - NET_ADMIN
      - SYS_MODULE
    ports:
      - "2017:2017"
      - 20170-20172:20170-20172
    volumes:
      - /data/service/v2ray:/etc/v2raya



version: "3"
services:
  v2raya:
    image: mzz2017/v2raya
    container_name: v2raya
    restart: always
    environment:
      - V2RAYA_V2RAY_BIN=/usr/local/bin/v2ray
      - V2RAYA_LOG_FILE=/tmp/v2raya.log
    ports:
      - 2017:2017
      - 20170-20172:20170-20172
    volumes:
      - /data/service/v2ray/v2raya:/etc/v2raya

```

## 3、配置

a.导入订阅、选择节点。

b.打开设置、开启端口转发，关闭IP转发；开启GFWList模式；地址与端口转发设置一下。

## 4、与quark-auto-save-x协作



# 六、部署Cloud Saver

## 1、地址

```json
https://github.com/jiangrui1994/CloudSaver
```

## 2、创建容器

```json
docker run -d --name cloudsaver \
  -p 8008:8008 \
  -v /root/cloudsaver/data:/app/data \
  -v /root/cloudsaver/config:/app/config \
  jiangrui1994/cloudsaver


version: "3"
services:
  cloudsaver:
    image: jiangrui1994/cloudsaver:latest
    container_name: cloud-saver
    ports:
      - 8008:8008
    volumes:
      - /data/service/cloudsaver/data:/app/data
      - /data/service/cloudsaver/config:/app/config
    restart: unless-stopped

```

## 3、配置

```
https://www.yuque.com/xiaoruihenbangde/ggogn3/ga6gaaiy5fsyw62l?#《CloudSaver部署与使用常见问题》 密码：me16
```

首次需要注册，管理员注册码为230713，普通用户注册码为9527。成功后可修改。

a.进入找到频道配置，赋值json，在项目上设置-批量导入。

b.设置代理服务器，将V2rayA搭好的IP和开放的端口填到这里，测试通过即可。

## 4、与quark-auto-save-x协作

将IP和服务端口填到quark-auto-save-x上，输入用户名和密码。

# 七、一键部署宝塔

## 1、地址

```json
https://www.bt.cn/new/download.html
```

## 2、一键部署命令

```
if [ -f /usr/bin/curl ];then curl -sSO https://download.bt.cn/install/install_panel.sh;else wget -O install_panel.sh https://download.bt.cn/install/install_panel.sh;fi;bash install_panel.sh ed8484bec
```

## 3、命令

### a.查看宝塔用户名密码

```
/etc/init.d/bt default

外网ipv4面板地址: https://121.43.199.222:27639/4e71ce57
内网面板地址:     https://172.21.254.252:27639/4e71ce57
username: AnRan
password: ********
```

### b.查看宝塔面板

```
bt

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
```

# 八、部署SmartStrm

# 

```json
https://github.com/Cp0204/SmartStrm
```

## 1、拉取镜像

```
docker pull registry.cn-shenzhen.aliyuncs.com/cp0204/quark-auto-save:latest

docker pull x1ao4/quark-auto-save-x:latest
```

## 2、启动镜像

```json
docker run -d \
  --name smartstrm \
  --restart unless-stopped \
  --network host \
  -p 8024:8024
  -v /root/smartstrm/config:/app/config \  # 挂载配置目录
  -v /root/smartstrm/logs:/app/logs \  # 挂载日志目录，可选
  -v /root/smartstrm/strm:/strm \  # 挂载 STRM 生成目录
  -e PORT=8024 \  # 管理端口，可选
  -e ADMIN_USERNAME=admin \  # 管理用户名
  -e ADMIN_PASSWORD=admin123 \  # 管理用户密码
  -e LICENSE= \  # 许可证字符串（如有）
  cp0204/smartstrm:latest


name: smartstrm
services:
  smartstrm:
    image: cp0204/smartstrm:latest
    container_name: smartstrm
    restart: unless-stopped
    network_mode: host
    volumes:
      - /data/service/smartstrm/config:/app/config # 挂载配置目录
      - /data/service/smartstrm/logs:/app/logs # 挂载日志目录，可选
      - /data/service/smartstrm/strm:/strm # 挂载 STRM 生成目录
    environment:
      - PORT=8024 # 管理端口，可选
      - ADMIN_USERNAME=admin # 管理用户名
      - ADMIN_PASSWORD=admin123 # 管理用户密码
      - LICENSE= # 许可证字符串（如有）
```

## 

# 九、部署rclone

```sh
rclone mount openList: Z: --network-mode --header "Referer:https://pan.baidu.com/" --header "User-Agent:pan.baidu.com" --file-perms 0777 --vfs-cache-mode full --vfs-fast-fingerprint --vfs-cache-max-size 10G --vfs-cache-max-age 168h --vfs-read-ahead 1G --buffer-size 512M --multi-thread-streams 32 --dir-cache-time 45s --log-level ERROR --cache-dir D:\RcloneCache
```

# 十、部署lxmusic-sync-server

LX-Music落雪音乐播放器-数据同步的服务

```sh
version: "3.8"
services:
  lxmusicsyncserver:
    image: woodchen/lxmusicsyncserver
    container_name: lxmusicsyncserver
    restart: always
    ports:
      - 19527:9527 # 左侧可改为你需要的自定义端口
    volumes:
      - /data/service/lxmusicsyncserver/logs:/server/logs # 左侧改为你自己的日志目录
      - /data/service/lxmusicsyncserver/data:/server/data # 左侧改为你自己的数据目录
    environment:
      - TZ=Asia/Shanghai
      - LX_USER_WANGYUMO=me20011119 # 连接码 ----- 一个密码群算一个用户
      - LX_USER_admin=admin123.
      - BIND_IP=0.0.0.0
      - PORT=9527
networks: {}

```

```
docker run -d --name=Dockge -p 5001:5001 -v /var/run/docker.sock:/var/run/docker.sock -v /volume1/docker/dockge/stacks:/opt/stacks -v /volume1/docker/dockge/data:/app/data -e DOCKGE_STACKS_DIR=/volume1/docker/dockge/stacks louislam/dockge:1
```

