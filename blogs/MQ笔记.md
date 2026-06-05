# MQ + Spring Boot 集成与常见使用教程

## 1. 先选型
- 业务异步、路由灵活、上手快：RabbitMQ
- 高吞吐日志流、事件流：Kafka

本笔记先讲 RabbitMQ（Spring Boot 业务项目最常见），最后附 Kafka 最小模板。

## 2. RabbitMQ 集成

### 2.1 引入依赖
```xml
<dependencies>
  <dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-amqp</artifactId>
  </dependency>
</dependencies>
```

### 2.2 application.yml
```yaml
spring:
  rabbitmq:
    host: 127.0.0.1
    port: 5672
    username: guest
    password: guest
    virtual-host: /
    listener:
      simple:
        acknowledge-mode: manual
        prefetch: 20
        retry:
          enabled: true
          max-attempts: 3
          initial-interval: 1s
```

### 2.3 声明交换机、队列、绑定
```java
@Configuration
public class RabbitConfig {
  public static final String EXCHANGE = "order.exchange";
  public static final String QUEUE = "order.create.queue";
  public static final String ROUTING_KEY = "order.create";

  @Bean
  public DirectExchange orderExchange() {
    return new DirectExchange(EXCHANGE, true, false);
  }

  @Bean
  public Queue orderQueue() {
    return QueueBuilder.durable(QUEUE).build();
  }

  @Bean
  public Binding orderBinding() {
    return BindingBuilder.bind(orderQueue()).to(orderExchange()).with(ROUTING_KEY);
  }
}
```

### 2.4 生产者发送消息
```java
@Service
@RequiredArgsConstructor
public class OrderProducer {
  private final RabbitTemplate rabbitTemplate;

  public void sendCreateOrder(OrderEvent event) {
    rabbitTemplate.convertAndSend(RabbitConfig.EXCHANGE, RabbitConfig.ROUTING_KEY, event);
  }
}
```

### 2.5 消费者（手动 ACK）
```java
@Component
public class OrderConsumer {

  @RabbitListener(queues = RabbitConfig.QUEUE)
  public void onMessage(OrderEvent event, Channel channel, Message message) throws IOException {
    long tag = message.getMessageProperties().getDeliveryTag();
    try {
      // 业务处理
      channel.basicAck(tag, false);
    } catch (Exception e) {
      // false,false: 拒绝且不重回队列（可进入死信）
      channel.basicNack(tag, false, false);
    }
  }
}
```

## 3. 常见实战能力

### 3.1 消息可靠投递
- 生产端确认（publisher confirm）
- 消费端手动 ACK
- 失败重试 + 死信队列（DLQ）

### 3.2 幂等消费
- 使用业务唯一 ID（如 `orderId`）去重。
- 落库时加唯一索引，防重复处理。

### 3.3 延迟消息
- RabbitMQ 常用方案：`TTL + DLX`。
- 场景：订单 30 分钟未支付自动取消。

## 4. 常见问题排查
1. 消息发送成功但没消费
- 检查交换机/路由键/绑定是否一致。

2. 消费重复
- 检查是否未 ACK 或业务异常后重试；补幂等。

3. 消费堆积
- 增加消费者实例、调大 prefetch、优化下游 DB/HTTP。

4. 消息丢失
- 检查是否持久化、是否开启 confirm、是否异常退出未处理。

## 5. Kafka 最小集成（可选）

### 5.1 依赖
```xml
<dependency>
  <groupId>org.springframework.kafka</groupId>
  <artifactId>spring-kafka</artifactId>
</dependency>
```

### 5.2 配置
```yaml
spring:
  kafka:
    bootstrap-servers: 127.0.0.1:9092
    consumer:
      group-id: demo-group
      auto-offset-reset: earliest
```

### 5.3 发送/消费
```java
@Service
@RequiredArgsConstructor
public class KafkaProducer {
  private final KafkaTemplate<String, String> kafkaTemplate;

  public void send(String msg) {
    kafkaTemplate.send("demo-topic", msg);
  }
}

@Component
public class KafkaConsumer {
  @KafkaListener(topics = "demo-topic", groupId = "demo-group")
  public void receive(String msg) {
    // handle
  }
}
```

## 6. 生产建议
- 先保证可靠性（不丢、不乱、不重）再追求吞吐。
- 消费逻辑必须幂等。
- 必须监控：生产速率、消费速率、积压量、失败率、重试次数。
- 出问题先止血（扩容/限流），再做根因分析。
