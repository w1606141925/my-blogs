# Redis + Spring Boot 集成与常见使用教程

## 1. 目标与版本建议
- JDK: `17+`
- Spring Boot: `3.x`
- Redis: `6.x/7.x`
- 客户端: Spring Data Redis（默认 Lettuce）

## 2. 引入依赖
```xml
<dependencies>
  <dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-data-redis</artifactId>
  </dependency>
  <dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-cache</artifactId>
  </dependency>
  <dependency>
    <groupId>com.fasterxml.jackson.core</groupId>
    <artifactId>jackson-databind</artifactId>
  </dependency>
</dependencies>
```

## 3. application.yml 配置
```yaml
spring:
  data:
    redis:
      host: 127.0.0.1
      port: 6379
      password: 123456
      database: 0
      timeout: 3000ms
      lettuce:
        pool:
          max-active: 16
          max-idle: 8
          min-idle: 2
          max-wait: 3000ms
  cache:
    type: redis
```

## 4. 配置 RedisTemplate（推荐 JSON 序列化）
```java
package com.example.demo.config;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.data.redis.connection.RedisConnectionFactory;
import org.springframework.data.redis.core.RedisTemplate;
import org.springframework.data.redis.serializer.GenericJackson2JsonRedisSerializer;
import org.springframework.data.redis.serializer.StringRedisSerializer;

@Configuration
public class RedisConfig {

  @Bean
  public RedisTemplate<String, Object> redisTemplate(RedisConnectionFactory factory) {
    RedisTemplate<String, Object> template = new RedisTemplate<>();
    template.setConnectionFactory(factory);

    ObjectMapper mapper = new ObjectMapper();
    mapper.registerModule(new JavaTimeModule());
    GenericJackson2JsonRedisSerializer serializer = new GenericJackson2JsonRedisSerializer(mapper);

    template.setKeySerializer(new StringRedisSerializer());
    template.setHashKeySerializer(new StringRedisSerializer());
    template.setValueSerializer(serializer);
    template.setHashValueSerializer(serializer);
    template.afterPropertiesSet();
    return template;
  }
}
```

## 5. 常见使用方式

### 5.1 String 缓存
```java
@Service
@RequiredArgsConstructor
public class CodeService {
  private final StringRedisTemplate stringRedisTemplate;

  public void saveCode(String phone, String code) {
    stringRedisTemplate.opsForValue().set("sms:code:" + phone, code, Duration.ofMinutes(5));
  }

  public String getCode(String phone) {
    return stringRedisTemplate.opsForValue().get("sms:code:" + phone);
  }
}
```

### 5.2 对象缓存
```java
@Service
@RequiredArgsConstructor
public class UserCacheService {
  private final RedisTemplate<String, Object> redisTemplate;

  public void putUser(UserDTO user) {
    redisTemplate.opsForValue().set("user:info:" + user.getId(), user, Duration.ofMinutes(30));
  }

  public UserDTO getUser(Long id) {
    return (UserDTO) redisTemplate.opsForValue().get("user:info:" + id);
  }
}
```

### 5.3 注解缓存
先开启：
```java
@EnableCaching
@SpringBootApplication
public class DemoApplication {}
```

使用：
```java
@Cacheable(cacheNames = "user", key = "#id")
public UserDTO getById(Long id) { ... }

@CacheEvict(cacheNames = "user", key = "#id")
public void deleteById(Long id) { ... }
```

### 5.4 分布式锁（基础版）
```java
Boolean ok = stringRedisTemplate.opsForValue()
    .setIfAbsent("lock:order:" + orderId, requestId, Duration.ofSeconds(10));
if (Boolean.TRUE.equals(ok)) {
  // do business
}
```

解锁建议使用 Lua 脚本，先比对 `requestId` 再删除，避免误删。

## 6. 常见业务场景
- 登录验证码（TTL）
- 热点数据缓存
- 计数器（浏览量、点赞）
- 排行榜（ZSet）
- 限流（计数器 + 过期时间）

## 7. 常见坑与规避
1. 序列化不统一
- 明确 key/value 序列化方案，避免乱码和反序列化失败。

2. 缓存雪崩
- 过期时间加随机值，如 `30m + random(0~5m)`。

3. 缓存穿透
- 空值缓存 + 布隆过滤器。

4. 大 key 问题
- 拆分数据结构，避免单 key 过大导致阻塞。

5. 线上禁用 `KEYS *`
- 用 `SCAN` 迭代。

## 8. 排查命令
```bash
redis-cli ping
redis-cli info memory
redis-cli info stats
redis-cli slowlog get 10
redis-cli monitor
```

## 9. 生产建议
- Redis 只做缓存，不做强一致主存储。
- 重要数据配合 MySQL 落库。
- 设计统一 key 命名规范：`业务:模块:主键`。
- 设置合理 TTL，避免永久 key 泛滥。
