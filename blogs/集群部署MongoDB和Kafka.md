# docker部署MongoDB集群

基于你的三台服务器 10.10.2.191、10.10.2.192、10.10.2.193，使用物理机 IP 的完整部署步骤：

## 1、环境准备

### 1.1 在所有三台服务器上创建数据目录

```sh
sudo mkdir -p /data/mongodb/db
sudo chmod -R 777 /data/mongodb
```

### 1.2 检查防火墙设置----------确保三台服务器的 27017 端口可以互相访问 -------很重要，端口已经要开放

```sh
sudo firewall-cmd --add-port=27017/tcp --permanent
sudo firewall-cmd --reload
```

## 2、docker命令--------在每一个服务器上创建容器

```sh
docker run -d \
  --name mongodb \
  -p 27017:27017 \
  -v /data/mongodb/db:/data/db \
  mongo:4.4.0 \
  mongod --replSet rs0 --bind_ip_all
```

##  3、配置副本集

### 3.1 连接到任意 MongoDB 节点

```sh
# 连接到 10.10.2.191 的 MongoDB
docker exec -it mongodb mongo
```

### 3.2 初始化副本集

```sh
##在 MongoDB shell 中执行：
##初始化副本集
rs.initiate({
  _id: "rs0",
  members: [
    {
      _id: 0,
      host: "10.10.2.191:27017",
      priority: 2
    },
    {
      _id: 1,
      host: "10.10.2.192:27017",
      priority: 1
    },
    {
      _id: 2,
      host: "10.10.2.193:27017",
      priority: 1
    }
  ]
})
```

## 3.3 等待副本集初始化完成

初始化后会自动切换到 rs0:PRIMARY> 或 rs0:SECONDARY> 提示符。

## 3.4 检查副本集状态

```sh
## 查看副本集状态
rs.status()

## 查看副本集配置
rs.conf()

## 查看主节点信息
rs.isMaster()
```

## 4、验证集群功能

### 4.1 测试数据复制

```sh
## 插入测试数据
use testdb
db.testcollection.insertMany([
  { name: "document1", value: 100, created: new Date() },
  { name: "document2", value: 200, created: new Date() },
  { name: "document3", value: 300, created: new Date() }
])
## 查询确认数据
db.testcollection.find()
```

### 4.2 验证从节点数据同步

```sh
## 连接到 10.10.2.192（192（假设是从节点）
docker exec -it mongodb mongo

## 允许从节点读取
rs.slaveOk()

## 查询数据，应该能看到主节点插入的数据
use testdb
db.testcollection.find()
```

## 5、添加用户

```sh
docker exec -it mongodb mongo

db.createUser(
    {
        user: "admin", //用户名
        pwd: "admin123", //密码
        roles: [
            {role: "root",db: "admin"},
            {role: "clusterAdmin",db: "admin"},
        ]
    }
)
```



# docker部署kafka集群，使用KRaft 模式

## 1. 准备工作-------- 生成集群 ID（在第一台服务器 10.10.2.191 上执行）

```sh
# 生成集群 ID
CLUSTER_ID=$(docker run --rm bitnami/kafka:latest kafka-storage.sh random-uuid)
echo "生成的集群 ID: $CLUSTER_ID"

# 记录下这个 CLUSTER_ID，后续在两台服务器上都要使用相同的值
# 例如：CLUSTER_ID="yO5XkX1xTSKKgSXH4zrOyQ"
```

## 2. 在三台服务器上分别部署 Kafka 节点

### 2.1 服务器 1 (10.10.2.191) - Node ID 1

```sh
# 设置集群 ID（替换为实际生成的 ID）
CLUSTER_ID="yO5XkX1xTSKKgSXH4zrOyQ"

# 部署 Kafka 节点 1
docker run -d \
  --name kafka-node1 \
  --restart unless-stopped \
  --network host \
  -e ALLOW_PLAINTEXT_LISTENER=yes \
  -e KAFKA_ENABLE_KRAFT=yes \
  -e KAFKA_CFG_NODE_ID=1 \
  -e KAFKA_CFG_PROCESS_ROLES=controller,broker \
  -e KAFKA_CFG_CONTROLLER_QUORUM_VOTERS="1@10.10.2.191:9093,2@10.10.2.192:9093,3@10.10.2.193:9093" \
  -e KAFKA_CFG_LISTENERS="PLAINTEXT://0.0.0.0:9092,CONTROLLER://0.0.0.0:9093" \
  -e KAFKA_CFG_ADVERTISED_LISTENERS="PLAINTEXT://10.10.2.191:9092" \
  -e KAFKA_CFG_LISTENER_SECURITY_PROTOCOL_MAP="CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT" \
  -e KAFKA_CFG_CONTROLLER_LISTENER_NAMES="CONTROLLER" \
  -e KAFKA_CFG_INTER_BROKER_LISTENER_NAME="PLAINTEXT" \
  -e KAFKA_KRAFT_CLUSTER_ID="yO5XkX1xTSKKgSXH4zrOyQ" \
  -v kafka_data_1:/bitnami/kafka \
  bitnami/kafka:latest
```

### 2.2 服务器 2 (10.10.2.192) - Node ID 2

```sh
Bash# 使用相同的集群 ID
CLUSTER_ID="yO5XkX1xTSKKgSXH4zrOyQ"

# 部署 Kafka 节点 2
docker run -d \
  --name kafka-node2 \
  --restart unless-stopped \
  --network host \
  -e ALLOW_PLAINTEXT_LISTENER=yes \
  -e KAFKA_ENABLE_KRAFT=yes \
  -e KAFKA_CFG_NODE_ID=2 \
  -e KAFKA_CFG_PROCESS_ROLES=controller,broker \
  -e KAFKA_CFG_CONTROLLER_QUORUM_VOTERS="1@10.10.2.191:9093,2@10.10.2.192:9093,3@10.10.2.193:9093" \
  -e KAFKA_CFG_LISTENERS="PLAINTEXT://0.0.0.0:9092,CONTROLLER://0.0.0.0:9093" \
  -e KAFKA_CFG_ADVERTISED_LISTENERS="PLAINTEXT://10.10.2.192:9092" \
  -e KAFKA_CFG_LISTENER_SECURITY_PROTOCOL_MAP="CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT" \
  -e KAFKA_CFG_CONTROLLER_LISTENER_NAMES="CONTROLLER" \
  -e KAFKA_CFG_INTER_BROKER_LISTENER_NAME="PLAINTEXT" \
  -e KAFKA_KRAFT_CLUSTER_ID="yO5XkX1xTSKKgSXH4zrOyQ" \
  -v kafka_data_2:/bitnami/kafka \
  bitnami/kafka:latest
```

### 2.3 服务器 3 (10.10.2.193) - Node ID 3

```sh
Bash# 使用相同的集群 ID
CLUSTER_ID="yO5XkX1xTSKKgSXH4zrOyQ"

# 部署 Kafka 节点 3
docker run -d \
  --name kafka-node3 \
  --restart unless-stopped \
  --network host \
  -e ALLOW_PLAINTEXT_LISTENER=yes \
  -e KAFKA_ENABLE_KRAFT=yes \
  -e KAFKA_CFG_NODE_ID=3 \
  -e KAFKA_CFG_PROCESS_ROLES=controller,broker \
  -e KAFKA_CFG_CONTROLLER_QUORUM_VOTERS="1@10.10.2.191:9093,2@10.10.2.192:9093,3@10.10.2.193:9093" \
  -e KAFKA_CFG_LISTENERS="PLAINTEXT://0.0.0.0:9092,CONTROLLER://0.0.0.0:9093" \
  -e KAFKA_CFG_ADVERTISED_LISTENERS="PLAINTEXT://10.10.2.193:9092" \
  -e KAFKA_CFG_LISTENER_SECURITY_PROTOCOL_MAP="CONTROLLER:PLAINTEXT,PLAINTEXT:PLAINTEXT" \
  -e KAFKA_CFG_CONTROLLER_LISTENER_NAMES="CONTROLLER" \
  -e KAFKA_CFG_INTER_BROKER_LISTENER_NAME="PLAINTEXT" \
  -e KAFKA_KRAFT_CLUSTER_ID="yO5XkX1xTSKKgSXH4zrOyQ" \
  -v kafka_data_3:/bitnami/kafka \
  bitnami/kafka:latest
```

## 3. 配置防火墙

根据您的系统选择合适的防火墙配置：

### CentOS/RHEL (firewalld) -------很重要，端口已经要开放

```sh
sudo firewall-cmd --permanent --add-port=9092/tcp
sudo firewall-cmd --permanent --add-port=9093/tcp
sudo firewall-cmd --reload
```

### Ubuntu/Debian (ufw)

```sh
sudo ufw allow 9092/tcp
sudo ufw allow 9093/tcp
```

### 通用 (iptables)

```sh
sudo iptables -A INPUT -p tcp --dport 9092 -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 9093 -j ACCEPT
```

## 4. 验证部署

### 检查容器状态（在每个服务器上执行）

```sh
docker ps | grep kafka
docker logs kafka-node1 --tail 20
```

### 测试集群功能（在任何一台服务器上执行）

```sh
# 进入 Kafka 容器
docker exec -it kafka-node1 bash

# 创建测试主题
kafka-topics.sh --create --topic test-topic \
  --bootstrap-server 10.10.2.191:9092 \
  --partitions 3 --replication-factor 3

# 列出所有主题
kafka-topics.sh --list --bootstrap-server 10.10.2.191:9092

# 查看主题详情
kafka-topics.sh --describe --topic test-topic \
  --bootstrap-server 10.10.2.191:9092
```

### 检查集群元数据状态

```sh
Bashdocker exec kafka-node1 kafka-metadata-quorum.sh \
  --bootstrap-server 10.10.2.191:9092 describe --status
```

## 5. 管理命令

### 停止和启动节点

```sh
# 停止节点
docker stop kafka-node1

# 启动节点
docker start kafka-node1

# 重启节点
docker restart kafka-node1
```

### 查看节点详细信息

```sh
docker exec kafka-node1 kafka-broker-api-versions.sh \
  --bootstrap-server 10.10.2.191:9092
```

## 6、注意

```sh
## 当多次在同一服务器上部署容器、检查CLUSTER_ID是否一致。清除容器时，记得执行
docker volume -f kafka-node1
```

## 7、Kafka-Map

```sh
kafka界面管理可以用这个：
http://10.10.2.191:9001/
账号/密码：  admin/admin
```

