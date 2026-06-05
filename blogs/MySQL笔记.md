# MySQL + Spring Boot 集成与常见使用教程

## 1. 目标与版本建议
- JDK: `17+`
- Spring Boot: `3.x`
- MySQL: `8.x`
- 驱动: `com.mysql:mysql-connector-j`

## 2. 引入依赖（JPA 方案，最快上手）
```xml
<dependencies>
  <dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-data-jpa</artifactId>
  </dependency>
  <dependency>
    <groupId>com.mysql</groupId>
    <artifactId>mysql-connector-j</artifactId>
    <scope>runtime</scope>
  </dependency>
  <dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-web</artifactId>
  </dependency>
</dependencies>
```

## 3. application.yml 配置
```yaml
spring:
  datasource:
    url: jdbc:mysql://127.0.0.1:3306/demo?useUnicode=true&characterEncoding=utf8&serverTimezone=Asia/Shanghai&useSSL=false
    username: root
    password: 123456
    driver-class-name: com.mysql.cj.jdbc.Driver
    hikari:
      maximum-pool-size: 20
      minimum-idle: 5
      connection-timeout: 30000
  jpa:
    hibernate:
      ddl-auto: update
    show-sql: true
    properties:
      hibernate:
        format_sql: true
server:
  port: 8080
```

## 4. 基础 CRUD 示例

### 4.1 实体类
```java
package com.example.demo.user;

import jakarta.persistence.*;
import lombok.Data;
import java.time.LocalDateTime;

@Data
@Entity
@Table(name = "users")
public class User {
  @Id
  @GeneratedValue(strategy = GenerationType.IDENTITY)
  private Long id;

  @Column(nullable = false, length = 64)
  private String username;

  @Column(nullable = false, unique = true, length = 128)
  private String email;

  private Integer status = 1;

  private LocalDateTime createdAt = LocalDateTime.now();
}
```

### 4.2 Repository
```java
package com.example.demo.user;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;

public interface UserRepository extends JpaRepository<User, Long> {
  Optional<User> findByEmail(String email);
}
```

### 4.3 Service
```java
package com.example.demo.user;

import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@RequiredArgsConstructor
public class UserService {
  private final UserRepository userRepository;

  public List<User> list() {
    return userRepository.findAll();
  }

  @Transactional
  public User create(User user) {
    return userRepository.save(user);
  }

  @Transactional
  public void delete(Long id) {
    userRepository.deleteById(id);
  }
}
```

### 4.4 Controller
```java
package com.example.demo.user;

import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/users")
@RequiredArgsConstructor
public class UserController {
  private final UserService userService;

  @GetMapping
  public List<User> list() {
    return userService.list();
  }

  @PostMapping
  public User create(@RequestBody User user) {
    return userService.create(user);
  }

  @DeleteMapping("/{id}")
  public void delete(@PathVariable Long id) {
    userService.delete(id);
  }
}
```

## 5. 常见使用场景

### 5.1 分页查询
```java
@GetMapping("/page")
public Page<User> page(@RequestParam int page, @RequestParam int size) {
  return userRepository.findAll(PageRequest.of(page, size, Sort.by("id").descending()));
}
```

### 5.2 事务控制
- 涉及多表写入必须加 `@Transactional`。
- 只读查询可用 `@Transactional(readOnly = true)`。

### 5.3 唯一约束防重复
- DB 层加唯一索引（如 `email`），优先于业务层判断。

## 6. 常见问题与排查

1. `Communications link failure`
- 检查 MySQL 是否启动、端口和防火墙。

2. 时区报错
- URL 增加 `serverTimezone=Asia/Shanghai`。

3. 中文乱码
- URL 增加 `useUnicode=true&characterEncoding=utf8`，表字符集用 `utf8mb4`。

4. 连接池不足
- 调整 `hikari.maximum-pool-size`，并排查慢 SQL。

## 7. 生产实践建议
- 禁止 `ddl-auto: update` 在生产自动改表，改用 Flyway/Liquibase。
- 开启慢查询日志，定期做索引审计。
- 关键 SQL 用 `EXPLAIN` 验证。
- 大促前压测连接池、慢 SQL、锁冲突。

## 8. 可选：如果你用 MyBatis
- 依赖换为 `mybatis-spring-boot-starter`。
- 保留同样的数据源配置。
- 用 Mapper XML 或注解写 SQL，复杂查询可读性更高。
