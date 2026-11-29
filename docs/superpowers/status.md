# 项目状态仪表盘

> AI 每次对话开始时读取此文件，了解项目当前状态和下一步行动。

---

## 当前阶段

**阶段**: 企业级交付完善
**当前计划**: [v1.0 客户交付版.md](plans/v1.0%20客户交付版.md)（最终客户交付总计划，基于企业交付阶段 A、B 已完成基线继续推进）
**原完善计划**: [enterprise-delivery-completion.md](plans/2026-08-13-enterprise-delivery-completion.md)（阶段 A、B 已完成，后续 C/D/E/F 已并入 v1.0 客户交付版）
**完善报告**: [enterprise-delivery-completion-report.md](specs/2026-08-13-enterprise-delivery-completion-report.md)
**当前 Issue**: [member-center.md](plans/2026-08-03-member-center.md)（Issue #7 已完成，会员权益继续暂缓并将在阶段 A 收口入口）
**内容管理**: [content-management.md](plans/2026-08-03-content-management.md)（Issue #6 已完成）
**商品管理**: [product-management.md](plans/2026-08-03-product-management.md)（Issue #3 已完成）
**管理后台登录**: [admin-login-and-framework.md](plans/2026-08-03-admin-login-and-framework.md)（Issue #2 已完成）
**管理后台基座**: [admin-base-framework.md](plans/2026-08-03-admin-base-framework.md)（Issue #1 已完成）
**后端分工**: [backend-three-person-division.md](plans/2026-07-24-backend-three-person-division.md)
**交易剩余工作**: [trade-remaining-work.md](plans/2026-07-26-trade-remaining-work.md)
**交易审计与兜底**: [trade-audit-and-fallback.md](plans/2026-07-31-trade-audit-and-fallback.md)
**设计规格**: [shop-miniprogram-design.md](specs/2026-06-22-shop-miniprogram-design.md)

## 进度概览

| 任务 | 状态 | 说明 |
|------|------|------|
| Task 1: Git 仓库初始化 | ✅ 完成 | 仓库结构、.gitignore、README |
| Task 2: 父 POM + 模块骨架 | ✅ 完成 | Maven 多模块结构 |
| Task 3: shop-common 公共模块 | ✅ 完成 | CommonResult, PageResult, BaseDO |
| Task 4: shop-starter-mybatis | ✅ 完成 | MyBatis-Plus 自动配置 |
| Task 5: shop-starter-security | ✅ 完成 | JWT + Spring Security |
| Task 6: shop-starter-web | ✅ 完成 | Web 统一配置 |
| Task 7: 数据库初始化 SQL | ✅ 完成 | 核心表结构 |
| Task 8: Product 模块 CRUD | ✅ 完成 | 商品分类+SPU 接口 |
| Task 9: Server 启动入口 | ✅ 完成 | Spring Boot 主应用 |
| Task 10: 小程序骨架 | ✅ 完成 | uni-app 首页+请求封装 |
| Phase1-子阶段1: 登录与会话 | ✅ 完成 | 微信登录+Token+刷新 |
| Phase1-子阶段2: 商品真实接口 | ✅ 完成 | Issue #10：分类、列表、详情与商品种子数据已接入数据库 |
| 管理后台内容运营（Issue #6） | ✅ 完成 | Banner/频道/品牌/专题 CRUD 后端接口 + 前端管理页面 |
| 管理后台会员中心（Issue #7） | ✅ 完成 | 会员列表+详情抽屉+评论管理 后端接口 + 前端管理页面 |
| 管理后台数据看板（Issue #8） | ✅ 完成 | 核心指标卡片 + 订单趋势图 + 状态饼图 + 热销TOP10 + 最近订单 |
| Phase1-子阶段3: 交易闭环 MVP | ✅ P0完成 | 购物车+地址+结算+订单+Mock支付+管理端发货+售后同意/拒绝/撤销+超时关闭+订单日志+自动验收 |

## 阻塞项

- 当前无开发环境阻塞；HBuilderX、微信开发者工具、Docker Desktop、WSL 2 与 Ubuntu 24.04 均已可用。
- Docker Desktop、WSL 2 与 Ubuntu 24.04 已可用；Docker/Ubuntu 虚拟磁盘、项目数据库、Redis 和项目 Maven 缓存均落在 D 盘。
- Node.js 24 与 uni-app Vue2 CLI 构建模式不兼容，须使用 HBuilderX 内置编译器

## 2026-06-28 迁移记录

- 从开源项目 platform-wxshop（Spring Boot 2.7 + Vue2）迁移到本项目架构
- 按照 plan1-demo-foundation 完成了全部 10 个 Task 的代码创建
- 后端采用 Spring Boot 3.5.16 + Java 25 + MyBatis-Plus 3.5.6
- 2026-07-24：后端运行时从 Java 17 升级到 Java 25，容器镜像同步切换到 Temurin 25
- 小程序采用 uni-app + Vue 2（从开源 wx-mall 的 uni-mall 版本复制，35 页面）
- 参考开源项目的业务逻辑（商品、购物车、订单等），按新架构重构
- 已删除 platform-wxshop 目录

## 2026-06-28 小程序前端定型

- 最终确定前端使用 **uni-app Vue2** 版本（从开源 wx-mall 的 `uni-mall/` 复制）
- 删除了之前的原生微信小程序版本 `shop-miniapp-native/`
- 删除了原始开源项目 `platform-wxshop/`
- 清理了原版项目中的 `skills/`、`agent/` 等无关目录
- API 地址已修改为 `http://127.0.0.1/app-api/`，指向本地 Java 后端
- 通过 HBuilderX 编译并运行到微信开发者工具，测试通过

## 2026-06-29 后端 Mock 接口完善

- 新增 `AppIndexController`：首页 7 个接口（banner、channel、brand、topic、newGoods、hotGoods、category）
- 新增 `AppMockController`：分类、商品列表（68个）、商品详情、品牌、专题、评论、购物车、用户等 mock 接口
- 新增 `AppAuthController`：mock 登录接口
- 所有接口使用 `@RequestMapping` 兼容 POST 请求（小程序 util.request 默认 POST）
- Spring Security 已放行所有 app-api 路径（包括 brand、comment、collect、buy）
- API 返回格式统一：`{code: 0, msg: "success", data: {...}}`

## 2026-07-09 商品数据与UI优化

- 整理商品与分类的关系，解决商品货不对板的问题（图片与文字匹配，且左侧分类点击时右侧展示对应的商品列表）
- 重新设计个人中心“我的服务”与“我的订单”图标，使用极简高级的矢量 SVG 替代原先 AI 渲染的 Cartoon/Emoji 拟物图标
- 将商品数据集抽离至 MockData 共享类中，彻底消除了冗余，保证连接后端时图片跟文字同样货真对板
- 优化了首页二级分类切换的交互痛点（当点击二级分类 Tab 时，自动隐藏首页庞大组件，首屏展示精美分类 Banner 与商品列表，切回“精选”时全部还原）
- 补全了金刚位（新人礼、会员、优惠券、分销）全部点击无响应的问题，加入了极具视觉吸引力的高保真模态框动效与页面跳转链接

## 2026-07-16 后续开发路径规划

- 新增 `2026-07-16-next-development-path.md`，作为 Plan1 完成后的阶段规划入口
- 明确后续按 Phase 0-5 推进：规划落地、核心交易闭环、会员营销、用户体验、管理后台、联调上线
- 明确每完成一个阶段必须中文 commit 并 push 到 GitHub
- 已验证 GitHub 推送通道：直连失败时使用 `http.sslBackend=openssl` 与本机代理参数可完成 push 检查

## 2026-07-17 首页顶部视觉微调

- 将首页顶部深墨绿色块调整为更浅、更低饱和的莫兰迪浅墨绿渐变
- 顶部背景加入低透明度横向细线纸纹，避免单一纯色块观感
- 将状态栏安全区并入顶部背景内部，实现首页顶部色块通顶、不露白
- 优化左上角品牌区可读性，局部加深背景并将标题文字改为深灰绿色
- 统一优化顶部文字对比度，搜索占位与分类 Tab 改为深鼠尾草灰绿色
- 金刚区由 emoji 切换为统一风格 SVG 服务图标，整体语言更一致
- 强化首屏层级关系，缩小头图与 Banner 割裂感，并提升卡片与购买按钮的前景感
- 优化首页中段信息节奏，突出“限时特惠”主活动卡并弱化公告栏存在感
- 将“今日主推 / 热销爆款 / 新品上架”切换区调整为更明确的胶囊式层级样式

## 2026-07-17 个人中心视觉升级

- 重构个人中心顶部登录区，增强会员入口存在感与信息主次
- 将“我的服务”拆分为高频服务与更多工具两组，降低入口平均感
- 新增克制的品牌页尾信息，填补页面下半部分留白并强化页面完成度
- 收敛会员卡视觉权重，并增强“我的订单”入口的状态感提示

## 2026-07-17 分类 / 详情 / 购物车视觉统一

- 分类页搜索栏、左侧类目导航、商品卡片与加购按钮统一为浅鼠尾草系卡片语言
- 商品详情页去除 emoji 式视觉点缀，重绘会员卡、服务保障标签、药食百科卡与搭配推荐卡
- 商品详情页分隔标题与信息卡层次进一步收敛，和首页、个人中心形成一致的莫兰迪风格
- 购物车页优化空状态、包邮进度条、商品卡片与底部结算栏，减少旧版工具感并增强整页完整度

## 2026-07-17 分类页排版重构

- 将分类页右侧商品区由拥挤的双列小方卡调整为更稳定的单列横向商品卡
- 收窄左侧一级分类宽度，释放右侧内容空间，改善标题、价格与操作按钮的阅读节奏
- 为分类标题区补充说明文案，强化栏目感，避免页面中上部过于单薄

## 2026-07-23 登录与会话子阶段完成 (Phase 1 - 子阶段 1)

### 后端变更
- 新增 `shop-module-member` 模块核心代码：
  - `MemberUserDO`：会员用户实体，映射 `member_user` 表
  - `MemberUserMapper`：MyBatis-Plus Mapper
  - `WxMaProperties`：微信小程序配置属性（appid/secret/mock-enabled）
  - `WxMaService`：微信 code2session 服务（支持 Mock 模式和真实模式）
  - `MemberAuthService`：登录/注册/Token 刷新/用户信息服务
  - `AppAuthController`：真实登录接口（`/app-api/auth/**`）
- 删除 `shop-module-product` 中的旧版 Mock `AppAuthController`
- 更新 `TokenAuthenticationFilter`：将 raw token 存入 credentials，支持 logout 删除
- 更新 `sql/init.sql`：`member_user` 表新增 `session_key` 字段
- 更新 `application-dev.yml`：新增 `wx.ma` 配置项（默认 Mock 模式）

### 前端变更
- `util.js`：请求 header 从 `token: xxx` 改为 `Authorization: Bearer xxx`
- `util.js`：新增 401 自动刷新 Token 逻辑（调用 `auth/refresh-token` 后重发原请求）
- `util.js`：新增 `_handleUnauthorized` 统一未授权处理（清 token + 跳转登录）
- `btnAuth.vue`：优化登录流程，兼容新版微信 `getUserProfile` 失败时直接用 code 登录

### 接口对照
| 接口 | 说明 |
|------|------|
| `POST /app-api/auth/LoginByMa` | 微信登录（code 换 token） |
| `POST /app-api/auth/refresh-token` | 刷新 Token |
| `POST /app-api/auth/logout` | 退出登录 |
| `GET /app-api/auth/user-info` | 获取当前用户信息 |

### 开发注意事项
- 微信登录默认 Mock 模式（`wx.ma.mock-enabled: true`），联调时改为 `false` 并填写 appid/secret
- 运行数据库需执行 `ALTER TABLE member_user ADD COLUMN session_key varchar(128) DEFAULT NULL;`
- 前端 mock 模式不受影响，`useMock: true` 时仍走本地 mock 数据

## 2026-07-24 真实微信登录联调完成

- 修复前后端字段名不一致：后端返回 `nickName`/`avatarUrl` → 改为 `nickname`/`avatar`/`mobile`（与前端 ucenter 页面匹配）
- 配置多环境启动：`dev,local` 双 profile，`application-local.yml` 存放真实 AppID/Secret（已 gitignore）
- 数据库密码修正：`application-dev.yml` 密码从 `qwerr521` 改为 `root`（与 Docker 容器一致）
- 前端切换真实后端：`util.js` 的 `useMock` 改为 `false`
- 微信开发者工具 AppID 配置：`project.config.json` 填入 `wx34175bfa441e4316`
- 验证通过：后端日志确认用户登录成功，前端"我的"页面正确显示"微信用户"+"欢迎回来"
- 关键经验：Maven 多模块项目修改子模块后需先 `mvn clean install -DskipTests` 再 `spring-boot:run`

## 2026-07-24 后端完善范围评估

- 已完成当前后端代码、SQL、前端接口清单与阶段计划的整体梳理
- 结论：后端当前处于"登录真实可用 + 商品基础 CRUD + 大量 Mock 接口"阶段
- 新增正式分工文档：`docs/superpowers/plans/2026-07-24-backend-three-person-division.md`
- 建议按 3 条并行开发线推进：
  1. 商品/内容真实化：商品分类、商品列表、商品详情、首页、搜索、收藏从 MockData 切到数据库
  2. 交易闭环：购物车、地址、结算、订单、库存、Mock 支付/微信支付适配
  3. 平台基础与运营能力：鉴权收口、管理后台接口、营销会员、课程、部署与可观测性

## 2026-07-24 后端三人分工文档发布

- 已将后端三人并行开发分工整理为正式计划文档
- 文档覆盖当前后端基线、三人职责、接口替换顺序、数据表范围、验收标准和协作规则
- 文档已挂载到状态仪表盘顶部，方便团队成员从 `status.md` 进入

## 2026-07-24 GitHub README 协作入口更新

- 已在仓库 README 增加“当前协作入口”
- GitHub 首页可直接进入项目状态仪表盘、后端三人分工文档和后续开发路径规划

## 2026-07-24 交易闭环 MVP 首版实现

- 新增 `shop-module-trade` 模块，并接入父 POM 与 `shop-server`
- 新增交易核心表：`member_address`、`trade_cart`、`trade_order`、`trade_order_item`、`pay_order`、`trade_order_logistics`
- 完成小程序端真实交易接口首版：
  - 购物车：数量统计、列表、加购、直接购买、改数量、删除、选中
  - 地址：列表、详情、保存、删除、简化地区列表
  - 结算：选中商品、默认/指定地址、固定运费与满额包邮、金额汇总
  - 订单：提交、列表、详情、取消、确认收货
  - 支付：Mock 预支付、Mock 支付成功确认、支付状态查询
- 将旧 `AppMockController` 中购物车、地址、订单、支付 Mock 路径迁移到 `/app-api/mock/**`，避免与真实接口冲突
- 前端 `payOrder` 支持识别后端 `mockPay` 标记，走现有仿微信支付页，并在确认支付后回调后端完成支付
- 商品快照优先读取数据库商品，当前商品真实接口未完成时临时回退 `MockData`，保证交易链路可先跑通
- 已验证：`cd shop-backend && mvn clean install -DskipTests` 构建通过

## 2026-07-24 修复订单列表始终展示同款商品 Bug

- 发现问题：无论购买何种商品，订单列表中始终展示为“东阿阿胶糕”。
- 根因分析：
  1. `MockData.getGoodsById` 中对 `id` 进行查找时使用了 `Long.valueOf(...) == id`，包装类对比导致比对为 `false`。查找失败后触发兜底逻辑 `return GOODS_LIST.get(0)`（东阿阿胶糕）。
  2. `TradeRequestUtils` 解析请求参数时，浮点格式字符串（如 `"1.0"`）触发 `Long.parseLong` 格式异常，导致 `goodsId` 降级退回 `0`。
- 修复措施：
  - `MockData.java` 改用 `Long.parseLong` 数值比对，并动态生成未知 ID 的兜底展示，防止统一替换成东阿阿胶糕。
  - `TradeRequestUtils.java` 增强数值容错解析，支持 `Number`、`Float/Double` 字符串格式转 `Long/Integer`。
  - 重新构建 `shop-backend` 并验证成功。

## 2026-07-24 本项目独立开发数据库初始化

- 发现本机 `3306` 已被非本项目 MySQL 占用，且 `root/root` 无法访问，为避免影响已有服务未做任何重置
- 新建本项目专用 Docker MySQL 容器：`shop-mysql`
- 容器内部端口 `3306` 映射到本机 `3307`
- 已执行当前 `sql/init.sql`，确认 `shop` 数据库和交易表创建成功
- `application-dev.yml` 数据库地址已调整为 `jdbc:mysql://localhost:3307/shop`

## 2026-07-24 本项目独立 Redis 启动

- 发现本机 `6379` 已被其他项目 Redis 使用，为避免 Token 与缓存串项目，未复用该 Redis
- 新建本项目专用 Docker Redis 容器：`shop-redis`
- 容器内部端口 `6379` 映射到本机 `6380`
- `application-dev.yml` Redis 端口已调整为 `6380`

## 2026-07-24 后端开发服务启动

- 已启动后端开发服务：`http://127.0.0.1:8085`
- 当前连接本项目专用 MySQL：`shop-mysql`，本机端口 `3307`
- 当前连接本项目专用 Redis：`shop-redis`，本机端口 `6380`
- 验证通过：`/app-api/product/category/list` 返回数据库分类数据
- 验证通过：未登录访问 `/app-api/cart/index` 返回 `401 请先登录`

## 2026-07-24 购物车问题修复

- 修复不同商品加购后在购物车显示为同一商品的问题：后端购物车 SKU 标识改为按 `goodsId + productId` 组合生成，避免首页/分类快捷加购传入相同 `productId` 时发生合并
- 小程序购物车页新增商品左滑删除交互：滑动商品行可露出“删除”按钮，并调用真实 `/app-api/cart/delete` 删除单个商品
- 优化购物车全选状态：空购物车不再被误判为全选
- 已清空本次测试购物车数据，避免旧错误数据继续影响页面展示
- 已验证：`mvn clean install -DskipTests` 构建通过
- 已验证：接口连续加购商品 1 和商品 2 时，购物车分别返回 `productId=1000000001` 与 `productId=2000000001`，删除单项正常

## 2026-07-26 交易闭环 P0 补洞

- 修复立即购买和购物车结算串单风险：`/app-api/buy/add` 不再直接复用普通加购逻辑，立即购买前会取消其他已勾选购物车项，并只保留本次商品进入结算
- 修复结算页选地址返回后刷新顺序：先读取本地 `addressId`，再请求 `/app-api/cart/checkout`
- 支付预下单增加状态校验：已支付、已取消、非待付款、金额异常、支付单已完成的订单不再返回支付参数
- 订单详情页操作按钮改为严格跟随后端 `handleOption`，不可取消的订单不再展示“取消订单”
- 已验证：`cd shop-backend && mvn clean install -DskipTests` 构建通过
- 已验证：启动 `shop-mysql`、`shop-redis` 后完成接口联调，立即购买只结算本次商品，Mock 支付成功后订单变为“待发货”，已支付订单再次预支付返回 `订单已支付`
- 已验证：取消订单后再次预支付返回 `当前订单不能支付`
- 已清理本次接口测试用户、购物车、地址、订单和支付单数据

## 2026-07-26 发货与物流 MVP

- 新增 `trade_order_logistics` 对应后端实体、Mapper、Service 和小程序端接口
- 新增 `/app-api/order/mock-ship`：开发用模拟发货接口，当前没有管理后台和真实物流时可将订单从“待发货”流转到“待收货”
- 新增 `/app-api/order/logistics`：订单物流查询接口，返回物流公司、物流单号、发货时间和模拟轨迹
- 订单列表和订单详情接口补充 `logistics` 信息，并在 `handleOption` 中返回 `ship`、`logistics`、`confirm` 操作状态
- 小程序订单列表、订单详情接入“模拟发货”和“查看物流”，不再停留在“物流查询功能开发中”
- 调整确认收货规则：只有“待收货”订单可确认收货，支付后的“待发货”订单需先发货
- 已验证：`cd shop-backend && mvn clean install -DskipTests` 构建通过
- 已验证：接口联调完成“支付成功 -> 待发货 -> 模拟发货 -> 待收货 -> 查看物流 -> 确认收货 -> 已完成”
- 已清理本次接口测试用户、购物车、地址、订单、支付单和物流单数据

## 2026-07-26 售后与退款 MVP

- 新增 `trade_after_sale` 售后表，并同步本地 `shop-mysql` 数据库
- 新增售后后端实体、Mapper、Service 和小程序端接口
- 新增 `/app-api/order/refund/apply`：用户申请退款/售后，订单进入“退款中”
- 新增 `/app-api/order/refund/detail`：查询订单售后信息
- 新增 `/app-api/order/refund/mock-approve`：开发用模拟退款审核通过，订单展示“已退款”，支付状态更新为已退款
- 订单列表和订单详情接口补充 `afterSale` 信息，并在 `handleOption` 中返回 `refund`、`refundApprove`
- 小程序订单列表、订单详情接入“申请退款”和“模拟退款通过”，不再停留在“退款申请功能开发中”
- 已验证：`cd shop-backend && mvn clean install -DskipTests` 构建通过
- 已验证：待发货订单可申请退款，申请后显示“退款中”，模拟审核后显示“已退款”
- 已验证：待收货订单可申请售后，模拟审核后显示“已退款”
- 已清理本次接口测试用户、购物车、地址、订单、支付单、物流单和售后单数据

## 2026-07-26 订单超时关闭与库存释放

- 新增交易订单配置 `trade.order`，支持配置待付款超时时间、自动关闭任务开关、单次处理批量和任务间隔
- 新增待付款订单自动关闭定时任务，默认每 60 秒扫描一次超时未支付订单
- `trade_order` 新增 `expire_time`、`close_time`、`close_reason` 字段，并新增 `idx_expire_status` 索引
- 提交订单时写入待付款过期时间，默认 30 分钟后超时
- 用户主动取消和系统超时关闭统一走同一套关闭逻辑：只有 `待付款 + 未支付` 状态更新成功后才回补库存、关闭待支付支付单
- 支付成功改为条件更新，只有数据库当前仍是 `待付款 + 未支付` 的订单才能变为待发货，避免支付确认与超时任务并发覆盖状态
- 商品扣库存与回补库存改为 SQL 原子增减，降低并发超卖和库存覆盖风险
- 已同步本地 `shop-mysql` 数据库表结构
- 已验证：创建订单后库存从 10 扣到 8，手动置为过期后自动关闭，库存回补到 10，支付单变为已关闭
- 已验证：已超时关闭订单再次支付返回失败，且定时任务重复扫描不会重复回补库存
- 已清理本次接口测试用户、购物车、地址、订单、支付单和测试商品数据

## 2026-07-26 订单状态日志

- 新增 `trade_order_log` 订单操作日志表，并同步本地 `shop-mysql` 数据库
- 新增订单日志实体、Mapper 和 `TradeOrderLogService`
- 订单详情接口新增 `orderLogs`，可返回订单操作时间线
- 已接入关键状态变化日志：提交订单、支付成功、用户取消、系统超时关闭、模拟发货、确认收货、申请售后、退款完成
- 日志记录操作来源、操作人、操作动作、订单状态前后值、支付状态前后值和操作说明
- 已验证：完整流程“提交订单 -> 支付成功 -> 发货 -> 确认收货 -> 申请售后 -> 退款完成”生成 6 条连续日志
- 已验证：取消流程“提交订单 -> 用户取消”生成 2 条连续日志
- 已清理本次接口测试用户、购物车、地址、订单、支付单、物流单、售后单、订单日志和测试商品数据

## 2026-07-26 交易模块剩余工作梳理

- 新增交易模块剩余工作正式清单：`docs/superpowers/plans/2026-07-26-trade-remaining-work.md`
- 按企业交付视角区分测试阶段与正式交付要求
- 按 P0/P1/P2 梳理剩余工作、必要性、验收标准和建议顺序
- 明确下一步优先推进管理端最小订单处理接口：订单列表、订单详情、发货、售后列表、售后同意/拒绝

## 2026-07-26 交易闭环 P0 企业验收项完成

- 新增管理端订单处理接口：
  - `/admin-api/trade/order/list`
  - `/admin-api/trade/order/detail`
  - `/admin-api/trade/order/ship`
- 新增管理端售后处理接口：
  - `/admin-api/trade/after-sale/list`
  - `/admin-api/trade/after-sale/approve`
  - `/admin-api/trade/after-sale/reject`
- 新增用户撤销售后接口：`/app-api/order/refund/cancel`
- `trade_after_sale` 补齐 `before_order_status`、`reject_reason`、`reject_time`、`cancel_time` 字段，并同步本地 `shop-mysql`
- 售后状态补齐：处理中、已退款、已拒绝、已撤销；拒绝和撤销后订单会恢复到申请售后前状态
- 小程序订单列表/详情默认隐藏“模拟发货”“模拟退款通过”等开发按钮，统一由 `TradeDevActionEnabled` 控制
- 小程序订单列表/详情新增“撤销申请”，订单详情展示售后拒绝原因
- 新增交易验收文档：`docs/superpowers/plans/2026-07-26-trade-acceptance.md`
- 新增自动验收脚本：`scripts/verify-trade-flow.ps1`
- 已验证：`cd shop-backend && mvn clean install -DskipTests` 构建通过
- 已验证：`.\scripts\verify-trade-flow.ps1 -BaseUrl "http://localhost:8085"` 自动跑通下单、支付、管理端发货、确认收货、售后同意、售后拒绝、用户撤销、超时关闭与库存回补
- 已清理本次验收测试用户、购物车、地址、订单、支付单、物流单、售后单、订单日志和测试商品数据

## 2026-07-26 GitHub 交易协作汇总更新

- 已更新仓库首页 `README.md`，新增“当前已完成内容汇总”
- 汇总交易闭环 P0 已完成能力、关键接口、关键表和验收脚本
- 新增“给其他同事的补充方向”，明确商品真实信息、支付、物流、管理后台前端、营销和客户资料对交易模块的影响
- 修正 README 本地开发口径：后端端口 `8085`、MySQL 端口 `3307`、Redis 端口 `6380`

## 2026-07-27 项目同步与本地容器检查

- 已同步远端 `main` 至 `fff6be5`（交易闭环 P0 企业验收项完成）。
- 已启动项目专用 `shop-mysql`（本地端口 `3307`）与 `shop-redis`（本地端口 `6380`），并通过 MySQL/Redis 存活检查。
- 发现当前本地 `shop` 数据库尚缺 `trade_after_sale`、`trade_order_log` 等新交易表；启动新版后端前应以增量迁移方式补齐表结构，避免重跑初始化脚本覆盖已有数据。
- 本机当前仅安装 JDK 17；后端已配置 Java 25，需安装并配置 JDK 25 后才能完成本地 Maven 构建。

## 2026-07-27 商品真实接口与数据库迁移 Epic 规划

- 新增规格：`docs/superpowers/specs/2026-07-27-product-real-api-and-migration-design.md`。
- 明确下一 Epic 先建立可重复执行的增量迁移，再切换商品分类、列表、详情和 SKU 库存到数据库读取。
- 已将实施拆分为迁移机制、商品列表、商品详情与交易快照、验收四个子 Issue；待规格评审后创建实施计划。

## 2026-07-27 数据库增量迁移实施计划

- 新增计划：`docs/superpowers/plans/2026-07-27-database-incremental-migration.md`。
- 首个子 Issue 聚焦可重复执行的交易 P0 数据库迁移，不修改商品接口，避免与现有 `feat/backend-product-real-api` 独立工作树冲突。
- 计划已明确迁移历史表、迁移 SQL、PowerShell 执行器、隔离数据库验收和真实本地库升级步骤。

## 2026-07-27 数据库增量迁移完成

- 新增 `sql/migrations/V20260727_01__trade_p0_schema.sql`，补齐交易 P0 的订单超时字段与索引、订单日志表、售后表和退款支付状态定义。
- 新增 `scripts/migrate-db.ps1`：按版本与 SHA-256 校验和执行迁移，并写入 `schema_migration_history`；重复执行会安全跳过已完成版本。
- 新增 `scripts/verify-db-migration.ps1`：在隔离临时数据库中验证首次迁移、结构完整性和重复执行幂等性。
- 已备份并升级本地 `shop` 数据库，确认 `trade_after_sale`、`trade_order_log`、`idx_expire_status` 和版本 `20260727_01` 存在。
- 本机已安装 Temurin JDK 25；Spring Boot 从 3.2.5 升级至 3.5.16 以支持 Java 25，后端全量 Maven 构建及可执行 JAR 打包完成。

## 2026-07-27 商品真实接口合并与联调完成

- 已将 `feat/backend-product-real-api` 与当前 `main` 的交易迁移内容合并，冲突仅涉及 `.gitignore` 和状态文档，均保留双方有效记录。
- 商品分类、分页列表、关键词筛选和商品详情接口已接入本地 MySQL；商品详情会返回 SKU 数据。
- 在 Temurin JDK 25 环境中，Maven 全模块测试通过，商品模块 `AppProductResponseAssemblerTest` 通过；完整打包生成可执行 JAR。
- 本地联调确认 `goods/count`、`catalog/index`、`goods/list` 和 `goods/detail` 均返回 `code: 0`，列表总数为 4，关键词“阿胶”可命中商品。

## 2026-07-30 首页内容与用户互动真实化推进

- Issue #11：已实现首页 Banner、频道、品牌、专题、新品、热销和分类楼层的数据库查询、内容种子和迁移；模块测试、全量构建、Docker 迁移和接口联调均通过。
- Issue #12：已在 `feat/user-interaction-mvp` 实现收藏、浏览足迹和商品评论的真实接口、数据迁移、小程序足迹接入，以及商品详情的收藏状态和评论摘要。
- `shop-module-product` 单元测试已覆盖首页内容排序/过滤、评论响应契约和商品详情互动摘要，并通过 `mvn test -pl shop-module-product -am`。
- 草稿 PR #13 汇总以上改动；Issue #11/#12 的 Docker 数据库迁移与真实接口联调条件已满足。

## 2026-07-31 交易环节二次自查

- Java 25 容器内 Maven 构建与现有 7 个商品模块测试通过；交易模块当前没有单元测试，显示 `No tests to run`。
- 现有 `scripts/verify-trade-flow.ps1` 主流程验收通过，但未覆盖鉴权、真实 SKU、重复购买、支付单金额、退款库存和并发状态竞争。
- 已确认 P0 安全问题：`/admin-api/**` 全部匿名放行；Mock 支付成功、模拟发货、模拟退款通过仅由前端隐藏，后端没有环境开关。
- 已确认商品与库存问题：交易仍按 SPU 读取价格和扣库存，使用合成 SKU ID，商品不存在时仍回退 `MockData`；待发货退款不回补库存。
- 已在隔离数据库复现购物车软删除唯一键冲突：同一用户第二次清理同一 SKU 时触发 `uk_user_sku` 重复键。
- 已通过接口复现退款数据不一致：订单已退款后 `pay_order` 仍为已支付，库存未回补，支付查询错误显示“未支付”。
- 数据库迁移验收脚本已被后续迁移破坏：临时基线缺少 `content_banner`，且历史记录数量断言仍固定为 1。
- Docker Compose 默认 Mock 登录配置无效：Dockerfile 强制 `prod`，`application-prod.yml` 又将微信 Mock 写死为 `false`。
- 本次审计测试数据已全部清理，临时后端已删除，MySQL/Redis 已恢复为停止状态。
- 交易侧下一步应先处理安全止血和数据一致性，再继续微信支付、营销或物流扩展。

## 2026-08-01 商品与交易可交付化规划

- 新增商品与交易可交付化实施计划，按“P0 安全止血 → 真实 SKU/库存 → 交易一致性 → 真实支付上线准备”推进。
- 商品负责人优先负责真实 SKU、规格选择、商品快照和库存协作；在真实商品链路完成前，不再扩展基于 MockData 的交易功能。

## 2026-08-01 Mock 契约优先决策与规划

- 决定采用“先完整 Mock、后逐项替换真实数据源”模式；Mock 仅替代数据来源，鉴权、金额校验、库存幂等、状态机和订单日志从第一天按真实规则执行。
- 新增对应设计规格和实施计划；首个开发任务为商品/SKU Mock Provider 与库存契约，后续以同一组自动验收逐项替换数据库、物流和微信支付实现。

## 2026-08-01 Mock 契约优先首个 Issue

- 已创建 [Issue #20：建立商品 SKU Mock Provider 与库存契约](https://github.com/QtImM/wechatMiniprogram_Store/issues/20)，建议分支为 `feat/mock-sku-inventory-contract`。
- Issue 覆盖 Mock SKU/库存数据、商品与库存服务契约、交易调用切换及契约测试；不改变小程序 API，也不提前接入真实支付或物流。

## 2026-08-01 Issue #20 实现与验证

- 商品模块新增可替换 `ProductSkuProvider`：开发环境默认启用稳定 Mock SKU/库存，配置 `product.provider=database` 时切换为数据库 SKU 实现。
- 交易模块不再直接访问 `MockData` 或 SPU 库存；购物车、结算、下单、取消/超时回补统一通过 SKU 契约，订单提交会重新读取当前 SKU 快照与价格。
- 已通过 `mvn test -pl shop-module-product,shop-module-trade -am`（9 项测试）和 `mvn clean install -DskipTests`（11 个模块）。Docker 守护进程不可达，隔离数据库迁移与交易自动验收待环境恢复后补跑。

## 2026-08-01 合并 SKU Mock 契约与后续 P0 规划

- 已将 `feat/mock-sku-inventory-contract` 合并并推送至 `main`；交易链路已统一通过可替换 SKU/库存契约读取商品快照与库存。
- 已复核剩余 P0，下一阶段优先处理管理端鉴权、Mock 写操作后端环境隔离、迁移验收基线与安全回归；对应规格与实施计划已创建。

## 2026-08-01 Issue #21 交易安全边界实现

- 已创建 [Issue #21：收紧交易管理端与 Mock 写操作权限边界](https://github.com/QtImM/wechatMiniprogram_Store/issues/21)，并在 `feat/trade-security-boundary` 实现。
- 新增配置注入的最小管理员登录与 `ROLE_ADMIN`；`/admin-api/**` 仅管理员可访问，发货与售后审批日志记录管理员 ID。
- 新增 `trade.mock-actions-enabled` 守卫，生产 profile 强制拒绝 Mock 支付、发货与退款审核；开发环境通过明确配置开启。
- 已通过模块测试、全量构建、Docker HTTP 鉴权、生产环境隔离、数据库迁移与完整交易验收。

## 2026-08-01 Docker 恢复与历史 P0 闭环

- Docker Desktop 数据盘已迁移到 `D:\DockerDesktop\data`，Ubuntu 24.04 已迁移到 `D:\WSL\Ubuntu-24.04`；Compose 的 MySQL/Redis 改用仓库下 `.docker-data` 绑定目录，项目 Maven 缓存固定在 `shop-backend/.mvn/repository`，大体积开发数据不再写入 C 盘。
- 修复 Compose 开发环境配置覆盖：使用 Spring Boot 标准数据源与 Redis 环境变量，启用数据库 SKU Provider、Mock 登录、管理员认证和开发态 Mock 写操作。
- 修复迁移验收的 MySQL 就绪等待、首页内容基线、动态迁移版本断言与 PowerShell 5.1 UTF-8 兼容；三个迁移版本首次执行和重复幂等执行均通过。
- 修复购物车逻辑删除唯一键冲突，删除与下单清理均改为物理删除；修复退款支付单查询、待发货退款 SKU 库存回补、无售后申请直接退款和退款查询状态错误。
- `scripts/verify-trade-flow.ps1` 已覆盖匿名/会员/管理员权限、重复购物车删除、真实 SKU、支付金额、无申请退款拒绝、完整履约售后和超时关闭，Docker HTTP 全链路验收通过并自动清理数据。
- 首页 7 个内容接口以及收藏、足迹、评论接口已完成 Docker/MySQL 联调，Issue #11/#12 的 Docker 阻塞验收项关闭。
- Dockerfile 已移除强制生产 profile，增加 Maven 持久缓存并在镜像构建中实际执行测试；11 个模块构建成功，商品模块 9 项与交易模块 2 项测试通过，独立生产 profile 容器确认 Mock 写接口返回业务码 `403`。

## 2026-08-01 商品负责人剩余 Issue 规划

- 已复核开放 Issue，确认多规格 SKU 已由 [Issue #15](https://github.com/QtImM/wechatMiniprogram_Store/issues/15) 覆盖，商品 SKU Mock Provider 已由 [Issue #20](https://github.com/QtImM/wechatMiniprogram_Store/issues/20) 覆盖，不重复建单。
- 新建 [Issue #22：将商品搜索与搜索历史切换为真实数据](https://github.com/QtImM/wechatMiniprogram_Store/issues/22)，建议分支 `feat/product-search-history`。
- 新建 [Issue #23：收口商品内容 Mock Provider 与正式 API 边界](https://github.com/QtImM/wechatMiniprogram_Store/issues/23)，建议分支 `feat/product-mock-provider-boundary`。
- 新建 [Issue #24：完善商品内容演示种子与自动验收数据集](https://github.com/QtImM/wechatMiniprogram_Store/issues/24)，建议分支 `feat/product-demo-seed`。
- 新建 [Issue #25：收口小程序商品正式 API 并完成端到端验收](https://github.com/QtImM/wechatMiniprogram_Store/issues/25)，建议分支 `feat/miniapp-product-api-acceptance`。
- 商品负责人建议执行顺序：`#22 → #15 → #23 → #24 → #25`；每张 Issue 独立分支、测试、提交、推送与合并，避免商品查询、详情装配和前端页面产生交叉冲突。

## 2026-08-01 Issue #22 商品搜索与搜索历史真实化

- 新增迁移 `V20260801_01__product_search_history.sql` 和搜索历史 DO/Mapper，按用户与关键词唯一约束实现重复搜索幂等更新和清空后恢复。
- `/app-api/search/index`、`helper`、`clearhistory` 已从 `AppMockController` 迁移到正式搜索 Controller；热门词、默认词和联想词均读取已上架数据库商品。
- 商品关键词列表第一页会为当前会员记录规范化搜索历史；匿名用户返回空历史且不写入，管理员身份也不会混入会员历史。
- 新增 5 项搜索服务测试，商品模块 14 项测试和 Docker 11 模块全量构建通过；4 个数据库迁移版本首次与重复执行通过。
- 新增 `scripts/verify-product-search.ps1`，双用户搜索历史隔离、重复关键词、清空互不影响、空关键词、下架商品过滤和测试数据自动清理均验收通过。
- [PR #26](https://github.com/QtImM/wechatMiniprogram_Store/pull/26) 已合并到 `main`，Issue #22 已自动关闭。
- 下一项切换到 [Issue #15：商品多规格与库存可售性读模型](https://github.com/QtImM/wechatMiniprogram_Store/issues/15)。

## 2026-07-31 Issue #15 商品多规格与库存可售性读模型完成

- 新增 [规格](specs/2026-07-31-product-sku-read-model.md) 与 [实施记录](plans/2026-07-31-product-sku-read-model.md)，明确只改商品模块和商品详情页，不触及 Issue #14 的交易模块或迁移文件。
- 商品详情接口现已解析全部 SKU 规格属性，返回稳定排序的规格维度、精确 SKU 矩阵、价格、图片、库存和可售状态，并保留 `goodsSpecificationIds`、`goodsNumber` 兼容字段。
- 无效、非整数或重复维度属性会按整条 SKU 安全降级，不再污染规格列表；完整 SKU 矩阵不依赖数据库返回顺序。
- 商品详情页按“规格维度 ID + 规格值 ID”精确匹配 SKU，支持缺货组合禁用、库存数量上限和 SKU 价格/图片切换；旧接口与 Mock 字段保持兼容。
- Docker 11 模块全量构建通过，商品模块 15 项与交易模块 2 项测试通过；前端 SKU 独立脚本和真实 MySQL/Redis 多规格详情 HTTP 验收均通过，测试数据自动清理。
- [PR #18](https://github.com/QtImM/wechatMiniprogram_Store/pull/18) 已合并到 `main`，Issue #15 已自动关闭；合并提交为 `ad925ed`。
- 下一项切换到 [Issue #23：收口商品内容 Mock Provider 与正式 API 边界](https://github.com/QtImM/wechatMiniprogram_Store/issues/23)。

## 2026-08-01 Issue #23 商品内容 Mock Provider 与正式 API 边界

- 新增商品目录 Provider 契约和配置路由，正式分类、列表、详情与关联商品 API 由 `product.provider` 在 Mock/数据库实现之间切换，Controller 不再感知数据来源。
- 删除 Controller 包中的 `MockData`；可复现商品种子迁入独立 Fixture，且只由 Mock 商品/SKU Provider 读取。
- `AppMockController` 现仅保留 `/app-api/mock/**` 兼容路径；热销、新品、品牌、专题与通用支持正式路径已迁入独立正式 Controller。
- 新增 `product.mock-endpoints-enabled` 统一守卫；开发环境可显式开启，生产 profile 无论开关值如何都返回业务码 `403`。
- Docker 11 模块全量构建通过，商品模块 23 项、交易模块 2 项测试通过；Mock、数据库和生产三模式 HTTP 验收通过。
- [PR #27](https://github.com/QtImM/wechatMiniprogram_Store/pull/27) 已合并到 `main`，Issue #23 已自动关闭；合并提交为 `ab31cd7`。
- 下一项切换到 [Issue #24：完善商品内容演示种子与自动验收数据集](https://github.com/QtImM/wechatMiniprogram_Store/issues/24)。

## 2026-08-01 Issue #24 商品内容演示种子与自动验收数据集

- 新增独立迁移 `V20260801_02__product_demo_seed.sql`，以稳定 `24xxxx` ID 幂等写入 7 个分类、6 件商品、10 个 SKU、首页内容和一组演示评论。
- 数据集覆盖上架/下架、热销/新品、二维多规格、部分组合缺货、全部缺货、SKU 差异价格与图片，并保持商品、分类、SKU、内容、会员和评论关联完整。
- 修复 PowerShell 5.1 向 MySQL 传输迁移 SQL 时的系统代码页转码问题，使用 Base64 保持 UTF-8 原字节，并在隔离数据库验收中加入中文字段字节断言。
- 新增 `scripts/verify-product-demo-seed.ps1`，已通过 D 盘持久化 MySQL/Redis 的迁移幂等、首页、分类、搜索、详情、SKU 可售性与评论 HTTP 验收。
- 商品模块 23 项测试、交易模块 2 项测试、Docker 11 模块全量构建及隔离数据库迁移重放均已通过。
- [PR #28](https://github.com/QtImM/wechatMiniprogram_Store/pull/28) 已合并到 `main`，Issue #24 已自动关闭；合并提交为 `cca579e`。
- 下一项切换到 [Issue #25：收口小程序商品正式 API 并完成端到端验收](https://github.com/QtImM/wechatMiniprogram_Store/issues/25)。

## 2026-08-01 Issue #25 小程序商品正式 API 收口

- 小程序请求层已删除本地 `utils/mock.js` 和 `useMock` 分支，商品内容统一请求正式 `/app-api/**`；后端明确返回的受控 Mock 支付适配保持不变。
- 首页频道与分类、分类页、商品详情、收藏、足迹和评论已清除硬编码业务数据与固定 SKU 快捷加购，补齐失败态、重试和登录引导。
- 新增商品正式 API 静态边界验收与 Docker HTTP 全链路验收，覆盖首页、分类、搜索、二维多规格、缺货、收藏、足迹和评论，并自动清理测试数据。
- 商品模块 23 项测试、前端静态验收、SKU 验收、Docker HTTP 验收和 HBuilderX 微信小程序编译均通过；微信开发者工具已识别项目 AppID 并成功打开源码项目。
- [PR #29](https://github.com/QtImM/wechatMiniprogram_Store/pull/29) 已合并到 `main`，Issue #25 已自动关闭；合并提交为 `a2181b7`。

## 2026-08-03 合并管理后台基座与主干最新进度

- 已将 `origin/main` 最新提交 `1d5a693` 合并到 `fix/wechat-production-readiness`，合并提交为 `90b65bf`；`shop-admin` 管理后台基座与主干商品、交易改动均已进入当前分支。
- 已按主干 Provider 架构解决商品快照冲突，并保留支付状态机、订单数据库分页、提交幂等、库存一致性及原工作区生产就绪改动。
- 修复后台基座缺失 `mock/` 目录导致无法构建、嵌套 Husky 导致依赖安装失败及 pnpm 版本不稳定问题，修复提交为 `020f558`。
- 后端使用本机 JDK 24 临时覆盖目标版本完成兼容验证：商品模块 25 项、交易模块 23 项测试全部通过；项目正式配置仍保持 Java 25。
- 管理后台 `pnpm build` 与 `pnpm typecheck` 均通过，生产构建产物约 2.21 MB。
- 原有未提交改动已恢复为未暂存状态；合并前备份分支与 stash 暂时保留，便于后续确认无误后清理。

## 2026-08-03 合并管理后台登录与基础布局

- 已将 `origin/main` 最新提交 `0901ac7` 合并到 `fix/wechat-production-readiness`，合并提交为 `ae427fa`；管理后台登录页、认证 API、用户状态及导航栏布局均已进入当前分支。
- 清理主干中误提交的 `shop-admin/.vite/` 与 `shop-backend/shop-server/.mvn/repository/` 构建缓存，共移除 208 个生成文件，并补充通用忽略规则；清理提交为 `1e10ceb`。
- 管理后台 `pnpm build` 与 `pnpm typecheck` 均通过；后端商品模块 25 项、交易模块 23 项测试全部通过。
- 原有生产就绪改动已无冲突恢复为未暂存状态；合并前备份分支与两份 stash 均继续保留。

## 2026-08-03 管理后台内容运营完成（Issue #6）

- 后端：新增 `ContentAdminService`，为 Banner/频道/品牌/专题提供统一的 CRUD 服务
- 后端：新增 `AdminContentController`，注册 16 个接口覆盖 `/admin-api/content/{banner,channel,brand,topic}` 的 list/create/update/delete
- 前端：Banner 管理页面 — 表格列表（图片预览+标题+链接+排序+状态）+ 新增/编辑对话框 + 启用/禁用切换
- 前端：频道管理页面 — 表格列表（图标+名称+链接+排序+状态）+ 新增/编辑对话框 + 启用/禁用切换
- 前端：品牌管理页面 — 表格列表（图片+名称+起售价+排序+状态）+ 新增/编辑对话框 + 分↔元价格转换
- 前端：专题管理页面 — 表格列表（图片+标题+副标题+价格说明+排序+状态）+ 新增/编辑对话框
- 前端：四个页面均使用 `el-tooltip` + `QuestionFilled` 问号图标为不直观字段提供帮助提示
- 前端 API 层（`content.ts`）和类型定义（`types.ts`）已在之前预先定义好，路由骨架已就绪
- TypeScript `vue-tsc --noEmit` 0 错误，后端 `mvn clean install -DskipTests` 0 错误
- 新增计划文档：`docs/superpowers/plans/2026-08-03-content-management.md`

## 2026-08-03 管理后台商品管理完成（Issue #3）

- 后端：`AdminProductController` 分页接口增加 name/categoryId/status 筛选，新增 `/detail` 接口
- 后端：新建 `AdminProductSkuController`，实现 `GET /admin-api/product/sku/list` 和 `POST /admin-api/product/sku/save-batch`
- 前端：分类管理页面 — 树形表格 + 增删改对话框 + 启用/禁用切换
- 前端：商品列表页面 — 筛选栏 + 分页表格 + 上架/下架快捷操作
- 前端：商品表单页面 — 基础信息、图片 URL、价格库存（分↔元转换）、HTML 详情
- 前端：SKU 规格编辑器 — 动态添加规格维度、笛卡尔积生成矩阵、逐行编辑价格/库存/图片
- 价格存储约定：后端 Integer（分），前端 UI Number（元），保存时 * 100
- `sliderPicUrls` 格式兼容：JSON 数组字符串和逗号分隔两种格式
- TypeScript `vue-tsc --noEmit` 0 错误，后端 `mvn install -DskipTests` 0 错误
- 新增计划文档：`docs/superpowers/plans/2026-08-03-product-management.md`

## 2026-08-03 管理后台会员中心完成（Issue #7）

- 后端：`shop-module-product` 新增 `ProductCommentDO` + `ProductCommentMapper`（继承 `BaseMapperX`），将 `product_comment` 表从 JdbcTemplate 直接访问升级为 MyBatis-Plus 标准实体
- 后端：`shop-module-member` 新增 `AdminMemberService`，使用 `JdbcTemplate` 跨模块查询收货地址、订单统计、收藏数和评论数
- 后端：`shop-module-member` 新增 `AdminMemberController`，提供 `GET /admin-api/member/user/page` 和 `GET /admin-api/member/user/detail` 接口
- 后端：`shop-module-product` 新增 `AdminCommentController`，提供 `GET /admin-api/product/comment/page`（批量关联用户昵称+商品名避免 N+1）和 `PUT /admin-api/product/comment/status` 接口
- 后端：`MemberUserMapper` 和 `ProductCommentMapper` 统一改为继承 `BaseMapperX`，使用项目标准 `PageParam` + `PageResult` 分页模式
- 前端：`types.ts` 新增 `MemberAddress`、`RecentOrder`、`MemberUserDetail` 类型，`ProductComment` 补充 `userNickname`、`spuName` 字段
- 前端：`member.ts` API 参数从 `page/size` 统一为 `pageNo/pageSize`，`getMemberDetail` 返回类型升级为 `MemberUserDetail`
- 前端：会员列表页面 — 昵称/手机号搜索 + 分页表格（头像、昵称、手机号、状态、注册时间）+ 点击行打开详情抽屉
- 前端：会员详情抽屉 — 基础信息卡片 + 数据概览（订单数/收藏数/评论数）+ 收货地址列表 + 最近订单
- 前端：评论管理页面 — 状态筛选 + 分页表格（用户、商品、评论内容、状态、时间）+ 审核通过/隐藏操作
- TypeScript `vue-tsc --noEmit` 0 错误，后端 `mvn install -DskipTests` 0 错误
- 新增计划文档：`docs/superpowers/plans/2026-08-03-member-center.md`

## 2026-08-05 小程序端会员中心完成

- 后端：`MemberUserDO` 新增 `memberLevel` 字段（1=白银会员 2=黄金会员），`sql/init.sql` 同步更新
- 后端：`MemberAuthService` 新用户登录时自动绑定白银会员（`memberLevel=1`），登录响应增加 `memberLevel` 字段
- 后端：新增 `AppMemberController`，提供小程序端 3 个接口：
  - `GET /app-api/member/center`：会员中心信息（等级、昵称、头像、权益列表）
  - `GET /app-api/member/gold-card`：黄金卡详情（价格、权益、对比数据）
  - `POST /app-api/member/gold-card/subscribe`：Mock 开通黄金会员（体验模式，直接升级 level=2）
- 小程序：新增 `pages/ucenter/member/member.vue` 会员中心页面（白银/金色双主题会员卡、权益列表、黄金卡推广卡片、会员说明规则）
- 小程序：新增 `pages/ucenter/goldCard/goldCard.vue` 黄金卡购买页面（金色 Hero 卡片、五大权益列表、白银 vs 黄金对比表、Mock 开通按钮）
- 小程序：个人中心入口对接，`goMember()` 改为导航到会员中心，VIP 徽章和统计行根据 `memberLevel` 动态展示白银/黄金状态
- 小程序：`api.js` 新增 `MemberCenter`、`MemberGoldCard`、`MemberGoldSubscribe` 三个 API 端点
- 小程序：`pages.json` 注册两个新页面
- 已验证：Maven `mvn install -DskipTests` 构建通过，后端 Spring Boot 启动成功
- 已验证：会员中心、黄金卡详情和 Mock 开通接口均正常响应

## 2026-08-06 合并主干最新管理后台与会员功能

- 已将 `origin/main` 最新提交 `77d73e1` 合并到 `fix/wechat-production-readiness`，合并提交为 `7a19d5a`；管理后台商品管理、内容运营、会员中心及小程序会员中心均已进入当前分支。
- 合并时保留双方进度记录，并在恢复原工作区时整合购物车库存校验与 SKU 规格展示、会员与设置/法律页面路由、个人中心会员入口与生产登录流程。
- 既有忽略规则继续生效，`shop-admin/.vite/` 与 `shop-backend/shop-server/.mvn/repository/` 构建缓存未重新进入 Git 跟踪。
- 管理后台 `pnpm typecheck` 与 `pnpm build` 均通过，生产构建产物约 2.29 MB；后端 11 个模块构建成功，商品模块 25 项、交易模块 23 项测试全部通过。
- 原有生产就绪改动已恢复为未暂存状态；合并前备份分支与 stash 继续保留。

## 2026-08-06 管理后台数据看板完成（Issue #8）

- 后端：新增 `DashboardService`，使用 `JdbcTemplate` 跨模块查询订单、商品、会员数据
- 后端：新增 `DashboardController`，提供 5 个接口：
  - `GET /admin-api/dashboard/summary` — 核心指标（今日订单数、今日销售额、商品总数、会员总数）
  - `GET /admin-api/dashboard/order-trend?days=7` — 订单趋势（每日订单量和销售额，支持 7/30 天切换）
  - `GET /admin-api/dashboard/order-status` — 订单状态分布饼图数据
  - `GET /admin-api/dashboard/top-products?limit=10` — 热销商品 TOP N（按已支付订单商品销量汇总）
  - `GET /admin-api/dashboard/recent-orders` — 最近 10 笔订单
- 前端：重构 `dashboard/index.vue`，包含 4 张指标卡片、订单趋势折线图（双 Y 轴）、订单状态饼图、热销商品横向柱状图、最近订单表格
- 前端：订单趋势支持 7 天 / 30 天切换，补齐无数据日期为 0
- 前端：`api/dashboard.ts` 完善类型定义（`OrderStatusItem`、`TopProduct`、`DashboardRecentOrder`）
- 前端：ECharts 按需引入（LineChart、PieChart、BarChart），图表支持窗口自适应
- 已验证：Maven `mvn install -DskipTests` 构建通过，`vue-tsc --noEmit` 0 错误
- 已验证：5 个 Dashboard API 接口全部正常响应

## 2026-08-06 管理后台订单与售后管理完成（Issue #4 + #5）

- 订单管理已完成状态 Tab、订单号与时间筛选、分页列表、详情抽屉、商品与金额明细、支付信息、订单日志时间线、发货弹窗和物流轨迹查看。
- 售后管理已完成状态筛选、分页列表、申请详情、同意退款二次确认及必填拒绝原因；非处理中售后单不显示审批按钮。
- 新增 `GET /admin-api/trade/logistics/detail` 管理端物流详情接口；订单列表补充用户 ID，售后列表批量补充用户 ID 与关联订单号。
- 修复发货前仅退款审批可能重复恢复库存的问题，并新增物流详情、售后关联订单号测试。
- 管理后台 ESLint、TypeScript 类型检查和生产构建均通过，构建产物约 2.32 MB；后端 11 个模块构建成功，商品模块 25 项、交易模块 25 项测试全部通过。
- 管理后台开发服务已启动于 `http://127.0.0.1:8848/`；当前环境无可连接浏览器实例，未执行自动截图验收。
- 本地 Docker MySQL、Redis 与后端服务已启动，后端监听 `http://127.0.0.1:8085/`；旧数据库已执行订单幂等字段与查询索引增量迁移，保留原有数据。
- 已修复 `TradeOrderServiceTest` 缺少 `PayOrderDO` Lambda 缓存初始化的问题，Docker JDK 25 镜像构建通过；管理员登录经后端直连和 Vite 代理验证均成功。

## 2026-08-06 交易演示数据与可替换 Provider 完成

- 新增退款与物流统一 Provider 契约，开发环境使用稳定 Mock 实现；生产环境默认使用 Disabled 实现，未配置真实渠道时不会伪造退款成功或物流轨迹。
- 售后审批改为使用明确的 `afterSaleId`，拒绝原因增加后端长度校验和并发状态保护；售后列表由全量内存分页改为 MyBatis-Plus 数据库分页。
- 售后单新增退款提供方、渠道退款单号、渠道说明和退款时间字段，并增加“退款处理中”状态，为后续微信退款异步结果预留稳定契约。
- 物流详情改为按需调用 Provider，订单列表不触发外部物流查询；发货状态更新增加条件更新，阻止并发重复发货。
- 新增 `sql/demo/trade_admin_demo.sql`，可重复生成 13 笔订单和 6 种售后状态；连续执行两次结果一致，仅操作预留演示 ID 区间。
- 管理后台已区分“待审核”和“退款处理中”，退款详情展示渠道退款单号；实际接口验证完成列表、物流、同意退款和拒绝退款全流程。
- 交易模块 29 项测试通过，Docker JDK 25 全模块镜像构建通过；管理后台 ESLint、TypeScript 类型检查和生产构建通过，产物约 2.32 MB。
- 新增规格与计划文档：`docs/superpowers/specs/2026-08-06-trade-demo-provider-design.md`、`docs/superpowers/plans/2026-08-06-trade-demo-provider.md`。

## 2026-08-07 整合主干最新进度并准备推送

- 已将 `origin/main` 最新提交 `1f292be` 合并到 `fix/wechat-production-readiness`，合并提交为 `b1da9f0`；管理后台数据看板与本地生产就绪、订单售后、交易 Provider 改动已整合到同一工作分支。
- 合并时保留数据看板、订单售后管理、交易演示数据与可替换 Provider 三组状态记录；`docs/superpowers/status.md` 冲突已人工合并。
- 已清理 `shop-miniapp/pages/ucenter/order/order.vue` 行尾空白，并确认当前仓库无 Git 冲突标记。
- 提交前验证：`git diff --check` 通过，管理后台 `pnpm typecheck` 与 `pnpm build` 通过；后端本机 Maven 因当前 JDK 24 不支持目标版本 25 失败，Docker Desktop 未启动导致 JDK 25 Docker 构建未能执行。

## 2026-08-07 生产就绪分支优化审查

- P0：真实微信支付服务尚未接入预支付主链路，支付回调 Controller、通知去重与主动查单仍缺失；当前 `PayOrderService` 固定返回 Mock 支付参数。
- P0：生产配置缺少启动期必填项校验，默认 Profile 仍为 `dev`；应在缺少数据库、Redis、管理员、微信登录和支付配置时拒绝启动。
- P0：退款 Provider 返回“处理中”后没有回调或定时查单完成状态收敛，售后单可能长期停留在处理中。
- P1：小程序仍包含 `payMock` 页面、分销/钱包“开发中”入口和外部测试图片资源；正式构建应排除测试路由与未完成功能。
- P1：请求层 loading 使用全局单定时器，并发请求会互相隐藏；刷新失败时多个请求还可能重复弹出登录提示，应改为引用计数和单次未授权导航。
- P1：并发预支付可能命中支付单唯一键后直接返回 500，并发售后申请可能生成重复售后单；需增加冲突回读、条件更新和数据库约束。
- P1：隐私同意时间只保存在客户端，后端未留存协议版本和同意记录；登录日志仍输出 OpenID，应在提审前整改。
- P2：清理未使用的 `TradeDevActionGuard`、`shop.mock.enabled` 配置和规格文档行尾空白，并补充真实支付、退款处理中、并发售后和生产配置集成测试。

## 2026-08-07 生产就绪关键问题整改完成

- 微信支付已接入真实 JSAPI 预下单，新增平台证书验签、AES-GCM 通知解密、商户/金额/币种校验、支付通知幂等流水及系统操作日志；失败回调明确返回 HTTP 500，避免被微信误判为处理成功。
- 小程序支付成功状态改为以后端 `/pay/query` 为准，微信回调延迟时展示“支付结果确认中”；删除模拟支付页、模拟发货和模拟退款客户端入口，并清理失效路由与 API 常量。
- 生产环境不再默认激活 `dev`，数据库、Redis、管理员、微信登录和支付配置改为启动期强校验；启动时实际解析商户私钥与平台证书，并校验登录 AppID 和支付 AppID 一致。
- 退款 Provider 增加状态查询契约，新增定时同步任务与管理后台人工同步入口；退款处理中状态可最终收敛为已退款，自动同步日志使用系统操作人。
- 支付预下单和售后申请增加唯一约束冲突回读、条件更新与幂等保护；新增支付渠道交易号、支付通知流水、售后订单唯一索引三组迁移。
- 登录流程将协议同意校验与版本化隐私凭证写入同一数据库事务，移除 OpenID 日志；请求 Loading 改为引用计数，未授权提示改为单实例处理。
- 已验证：后端 `mvn -q -pl shop-server -am test -Djava.version=24` 通过，交易模块共 31 项测试；管理后台 TypeScript 检查与生产构建通过，产物约 3.01 MB；小程序 JS 语法及 36 个路由文件检查通过。
- 当前 Docker Desktop 未启动，`V20260807_01` 至 `V20260807_03` 三份 MySQL 增量迁移尚未执行容器集成验证；小程序完整构建仍需使用 HBuilderX 内置编译器。

## 2026-08-08 生产交易闭环第二轮收口

- 黄金会员体验开通改为开发环境显式开关，生产接口拒绝免费升级；会员中心与黄金卡页面不再展示尚未落地的价格、折扣、优惠券和优先发货承诺。
- 微信支付增加统一签名请求超时、商户单号主动查单、5 秒查询节流和定时对账；回调丢失时可按微信成功状态补记，取消或超时订单会先关闭微信支付单。
- 新增微信退款 Provider，使用售后单号保证退款幂等，支持成功、处理中和失败终态；退款失败会恢复订单，已拒绝、已撤销或退款失败的售后允许重新申请。
- 售后表移除订单唯一约束并新增普通索引，支付单新增最近查单时间和扫描索引；新增 `V20260808_01`、`V20260808_02` 两份增量迁移。
- 管理后台 Nginx 镜像新增 `/admin-api/` 代理、SPA 回退、静态缓存和健康检查；生产 CORS 改为必须显式配置来源，禁止通配符。
- 已合并远端主干 `3703aa6` 的手机号快速登录能力；合并时保留协议同意校验与版本留痕，移除硬编码局域网地址及 OpenID、手机号日志，并保留普通微信身份登录作为授权拒绝后的备用入口。
- 已验证：后端在本机 JDK 24 临时覆盖项目 Java 25 目标后完成 clean build，交易模块 36 项测试全部通过；管理后台 TypeScript 检查和生产构建通过，产物约 3.01 MB；`git diff --check` 通过。
- 当前限制：本机 Docker Desktop 未启动且无 MySQL 客户端，新增迁移与 Nginx 镜像尚未完成真实容器执行；正式微信支付与退款仍需使用商户测试凭据做沙箱或小额联调。
- 已确认 `origin/main@3703aa6` 为生产就绪分支祖先，本地 `main` 已通过 fast-forward 合并全部生产闭环改动，未产生额外冲突或历史改写。

## 2026-08-10 拉取远端头像昵称更新

- 本地 `main` 已从 `8ba1925` 快进到 `origin/main@caa37da`，合入“修改头像和昵称”更新。
- 本次远端更新新增小程序个人资料页、个人资料保存接口和个人中心头像昵称入口。
- 拉取后发现 `pages.json` 误删账号设置、隐私政策、用户协议路由注册，但相关入口仍在页面中引用；已补回三条路由并保留新增个人资料页。
- 已验证：相关四个页面路由均已注册，`git diff --check` 通过，后端 `shop-module-member` 模块 `mvn -q -pl shop-module-member -am test "-Djava.version=24"` 通过。
- 当前注意：小程序头像保存依赖 `upload/image` 上传接口，但仓库内尚未发现对应后端实现；上传失败时页面会尝试保存本地临时路径，后续需要补正式上传能力或调整头像保存策略。

## 2026-08-10 交易链路并发与后台筛选加固

- 后端：确认收货改为 `订单ID + 用户ID + 待收货 + 已支付` 条件更新，避免与售后申请并发时覆盖订单状态。
- 后端：购物车同 SKU 加购改为处理唯一键并发冲突，已有购物车走数据库原子自增并保留 99 件上限。
- 后端：售后同意退款先把售后单从“待审核”锁定到“退款处理中”后再调用退款渠道，退款成功、处理中、失败均从锁定状态收敛；用户撤销售后改为条件更新。
- 后端：订单列表售后状态补充 `退款失败` 映射，避免后台/小程序列表显示“未知”。
- 小程序：订单列表和订单详情的退款/售后入口改为先选择申请原因，再确认提交，避免固定原因直接提交。
- 管理后台：订单列表新增用户 ID、手机号前缀、支付状态筛选；售后列表新增订单 ID、用户 ID 筛选。
- 已验证：`mvn -q -pl shop-module-trade -am test "-Djava.version=24"` 通过，`corepack pnpm typecheck` 通过，`corepack pnpm build` 通过，小程序订单相关页面脚本解析通过，`git diff --check` 通过。

## 2026-08-11 管理后台本地运行

- 已停止占用 8085 的旧 `shop-backend` Docker 容器，保留 `shop-mysql` 与 `shop-redis` 依赖容器运行。
- 已基于当前源码执行 `mvn -pl shop-server -am package -DskipTests "-Djava.version=24"` 并打包成功。
- 已通过 `java -Dspring.profiles.active=dev -jar shop-server/target/shop-server-1.0.0-SNAPSHOT.jar` 启动后端，8085 登录接口返回成功。
- 已通过 `corepack pnpm dev` 启动管理后台前端，Vite 服务运行在 `http://localhost:8848/`，代理指向本地 8085 后端。

## 2026-08-11 管理后台演示数据乱码修复

- 已确认乱码来源是本地 MySQL 中部分演示数据被错误客户端字符集导入，前端菜单与静态文案编码正常。
- 已新增 `V20260811_01__repair_demo_seed_utf8.sql`，修复商品、会员、订单、订单商品、物流、售后和订单日志中的演示中文字段。
- 已给 `sql/demo/trade_admin_demo.sql` 补充 `SET NAMES utf8mb4`，降低后续命令行重新导入演示数据时再次乱码的概率。
- 已将修复 SQL 复制到 `shop-mysql` 容器内执行，数据看板 `top-products` 与 `recent-orders` 接口已返回正常中文；`git diff --check` 通过。

## 2026-08-11 商品前后台数据联动

- 已确认当前开发库缺少完整商品与内容运营迁移，导致后台商品列表只有早期测试商品，小程序商品展示无法被后台完整管理。
- 已为内容、互动、商品演示种子迁移补充 `SET NAMES utf8mb4`，避免中文种子再次因命令行导入编码不一致变成乱码。
- 已新增 `V20260811_02__sync_frontend_products_to_database.sql`，将小程序原 ProductMockFixture 的 13 个展示商品、5 个前台分类、基础 SKU、Banner、频道、品牌、专题、专题商品关联和示例评论同步到数据库。
- 已在本地 `shop-mysql` 执行所需迁移；当前后台商品总数 19 个，其中 18 个上架商品会被小程序端展示，另 1 个下架商品仅用于后台状态演示。
- 已验证：后台商品分页总数 19，小程序商品列表总数 18，且小程序返回的所有商品名均存在于后台商品分页；`index/banner`、`index/channel`、`index/brand`、`index/topic`、`index/newGoods`、`index/hotGoods`、`index/category`、`catalog/index`、`goods/category`、`goods/detail`、`goods/related` 均返回成功；`git diff --check` 通过。

## 2026-08-11 企业级交易与商品数据一致性加固

- 新增实施计划 `2026-08-11-enterprise-trade-product-integrity.md`，按库存、金额、状态、商品聚合保存、数据库约束和持续对账六个维度执行上线前收口。
- SKU 库存成为唯一可售库存源：交易必须严格命中 `spuId + skuId`，扣减和回补后自动同步 SPU 汇总库存；购物车数量更新增加旧数量条件，避免连续点击和并发请求覆盖。
- 商品后台改为 SPU 与 SKU 单事务保存，已有规格保留 SKU ID；后台库存撞上并发成交时返回冲突，已被购物车或未结束订单引用的规格和商品禁止删除；上架商品强制校验分类、主图、价格、库存和有效 SKU。
- 支付成功按订单明细增加真实销量，全额退款成功冲减销量；经营看板销售额改按支付时间统计并排除退款订单，热销商品按 SPU 汇总，金额汇总使用溢出保护。
- 订单、支付单和售后单号改为毫秒时间加 UUID 随机段；管理端发货先条件锁定订单再写物流，并严格校验物流公司与物流单号。
- 新增 `V20260811_03__commerce_data_integrity_constraints.sql`，在数据库层禁止负库存、非法价格和数量、订单金额公式错误、明细小计错误及非正支付/退款金额；修复一笔历史退款成功但支付单未同步的演示脏数据。
- 新增 `V20260811_04__member_level_schema_alignment.sql`，修复会员代码读取 `member_level` 但旧数据库缺列导致新用户无法登录的问题；当前本地库已建立完整迁移历史。
- 解决重复迁移版本：专题商品关系迁移从重复的 `V20260804_01` 调整为唯一版本 `V20260804_02`；迁移验收改为从完整 `init.sql` 建库并重放全部迁移。
- 新增 `scripts/verify-commerce-consistency.ps1`，持续检查库存汇总、最低价、可售 SKU、购物车孤儿数据、订单与明细金额、支付金额、订单/退款状态、真实销量及前后台商品 ID 一致性。
- 自动验收结果：后端 `mvn -q -pl shop-server -am test "-Djava.version=24"` 通过；管理后台类型检查和生产构建通过；隔离数据库完整迁移、强制重放种子和重复迁移通过；交易闭环脚本全部场景通过；最终数据对账零异常。
- 当前运行：后端 `http://localhost:8085`，管理后台 `http://localhost:8848`；后台商品 19 个，小程序上架商品 18 个，前台商品均可在后台管理。
- 上线边界：代码和本地数据库一致性门禁已完成；真实资金上线仍必须使用客户微信商户号、证书、API v3 密钥和回调域名完成 JSAPI 支付、回调丢失查单、关单、退款成功/处理中/失败的小额联调。

## 2026-08-11 首页运营入口排版修复

- 修复 Banner 下方运营入口固定单行布局：改为最多五列的自适应网格，入口超过五项时自动换行，不再压缩图标和串联标题。
- 入口标题增加单元格宽度、单行省略和居中约束；图标改为完整填充，并在远程图片加载失败时回退本地内置图标。
- 前端按跳转地址过滤重复入口；新增 `V20260811_05__deduplicate_home_channels.sql`，停用历史迁移留下的 6 个重复演示入口。
- 本地接口当前只返回“新品首发、热销爆款、全部分类”3 个正式入口。
- 已验证：本地迁移执行通过，隔离数据库全量重放和幂等重放通过，首页脚本语法检查通过，HBuilderX 微信小程序全量编译及差量编译通过。

## 2026-08-11 企业级交付审计

- 已完成小程序、管理后台、商品、SKU、库存、购物车、订单、支付、退款、售后、物流、会员、权限、内容运营和部署运维的端到端代码审查。
- 当前交易主干已具备金额分制、下单幂等、条件扣减与回补库存、支付验签、主动查单、订单日志和数据一致性校验，但尚未达到企业生产验收标准。
- P0 阻断项包括：退货退款缺少退货物流与收货质检状态机、后台仍是共享明文配置账号且无 RBAC、手机号快速登录被安全规则拦截、手机号可绕过微信验证直接修改、头像上传接口缺失、前台仍暴露优惠券和付费会员等未闭环能力。
- P1 项包括：库存无流水和人工调整审计、分类与内容 CRUD 缺少引用校验、购物车不刷新下架和改价状态、运费硬编码、物流仅支持整单单包裹、会员敏感字段直接返回管理端、定时任务无多实例调度锁、生产缺少指标告警与自动迁移门禁。
- 验证结果：后端 70 个测试全部通过；管理端类型检查和生产构建通过；隔离数据库迁移与重放通过；商品交易一致性对账通过；交易闭环自动验收通过；匿名手机号登录实测返回业务码 401，确认该链路当前不可用。
- 本轮仅审计与记录结论，未修改业务代码；后续整改应按 P0 身份与权限、售后状态机、库存账本、虚假功能下线或闭环、P1 运营与生产能力的顺序推进。

## 2026-08-11 非会员域企业级整改完成

- 会员资料、手机号、头像、付费会员和会员后台按要求暂缓；本轮仅把收货地址作为交易结算数据做唯一默认地址、字段校验和并发保护。
- 售后完成仅退款、部分商品退款和退货退款状态机，增加售后商品快照、退货物流、寄回期限、商家收货质检、退款中/失败同步、销量冲减与库存幂等回补。
- 库存改为可重算账本：下单扣减、取消回补、售后回补和后台调整均记录库存流水；现有库存已补期初流水，脚本校验逐笔余额连续且当前库存等于流水汇总。
- 商品、分类和运营内容增加父子引用、上下架、SKU、价格库存、图片链接、危险详情 HTML、专题商品和重复数据校验；购物车实时刷新下架、改价和库存状态，失效商品禁止结算。
- 管理后台改为数据库 BCrypt 认证，支持账号锁定、角色权限、实时禁用、登录日志和操作审计；修复历史损坏的默认管理员哈希与缺失的管理员头像字段，生产环境禁止默认密码启动。
- 支付与退款补齐累计退款金额、支付前过期关单、微信退款原支付金额、失败通知审计和真实 HTTP 状态；经营看板区分当日实收、退款和净销售，热销销量与金额扣除成功售后。
- 物流接入快递 100 查询协议和 30 分钟缓存，统一物流编码与单号校验；超时关单、支付对账、退款同步、退货超时和自动收货任务均使用数据库分布式锁。
- 生产侧增加迁移版本门禁、Actuator 健康检查、非 root 后端镜像、容器健康检查、Nginx 安全响应头、显式 CORS 与生产配置完整性校验。
- 数据库迁移已推进至 `V20260811_14`；隔离空库全量迁移、迁移重放和幂等执行通过，当前开发库已应用全部迁移。
- 发布验收通过：后端 `mvn -q clean package "-Djava.version=24"`、管理端 TypeScript 检查与生产构建、小程序微信端编译、完整交易闭环、商品交易一致性 14 项对账、管理员登录/RBAC/看板及真实 401/404 冒烟。
- 当前运行：后端 `http://localhost:8085`，管理后台 `http://localhost:8848`；后台商品 19 个，其中 18 个上架，小程序商品 ID 与后台上架商品完全一致。
- 企业环境上线前仍须完成：替换默认管理员口令，配置微信商户号/证书/API v3 密钥和支付回调，配置快递 100 customer/key，以真实小额订单验收支付、回调、查单、退款和物流轨迹。
- 当前履约模型为整单单包裹和统一基础运费；若客户业务要求拆单多包裹、区域运费模板、仓库分配或 WMS/ERP 对接，应作为下一阶段明确业务规则后实施，不可用当前整单模型冒充支持。

## 2026-08-12 企业级整改版本发布

- 已将非会员域企业级整改、首页运营入口排版修复、数据库迁移 `V20260811_05` 至 `V20260811_14`、自动验收脚本和交付文档整理为主干版本并推送至 GitHub `origin/main`。
- 发布前确认本地 `main` 与远端基线无分叉，构建产物、运行日志及本机配置未纳入版本库；会员域继续保持暂缓。

## 2026-08-12 企业交易可靠性第二轮整改

- 退款审批改为“本地可靠提交、事务提交后调用渠道、数据库任务持续恢复”的两阶段流程；任务具备原子领取、占用租约、幂等退款号、失败退避、最大自动尝试次数及管理员人工同步能力。
- 修复首次退款领取的时间精度边界：立即任务使用空执行时间，避免 Java 纳秒时间写入 MySQL `DATETIME` 后取整导致提交后监听器领取失败。
- 订单新增不可变 `finish_time`，用户确认和系统自动确认均写入；七天售后时限不再受订单通用更新时间漂移影响，历史完成订单由迁移一次性回填。
- 退货超期批处理改为逐单 `REQUIRES_NEW` 事务，一条记录发生状态冲突不会回滚整批任务。
- 商品库存变更要求 4 至 200 字调整原因，库存流水记录真实管理员 ID；新增、删除 SKU 和数量调整均进入同一审计链路，SPU 独立更新接口继续禁止直接修改库存、价格和销量。
- 管理端订单和售后查询统一为无请求体 `GET`，审批、发货、同步等命令保持 `POST`；不支持的方法返回标准 HTTP 405，不再误报系统 500。
- 新增迁移 `V20260812_01__refund_reliability_and_order_finish_time.sql`，初始化脚本和生产启动迁移门禁同步推进；隔离空库 31 个迁移、种子强制重放和全量幂等重放通过。
- 自动验收：后端 83 个测试零失败；管理后台 TypeScript 检查与生产构建通过；交易闭环覆盖下单、支付、发货、确认收货、同意退款、拒绝退款、撤销售后、超时关单和库存回补；完成后 14 项商品交易对账零异常，18 个上架商品前后台 ID 完全一致。
- 本地验收使用 Mock 支付退款渠道；企业生产资金上线仍必须注入客户微信商户凭据，并以小额实单验证支付回调、主动查单、退款处理中、成功、明确失败和网络超时恢复。

## 2026-08-13 企业交付完整度复审

- 本轮仅做代码、配置和运行验收复审，未修改业务代码；当前 `main` 与 `origin/main` 同步于 `af06da6`。
- 已闭环能力：数据库商品源、前后台上架商品一致、SPU/SKU 原子保存、库存并发扣减与全量流水、订单金额快照、支付回调和主动查单、超时关单、发货与自动收货、按商品数量售后、退货物流、可靠退款任务、库存与销量幂等回补、数据库 RBAC、登录锁定、操作日志、迁移门禁和生产配置校验。
- 当前验收：后端 83 个测试零失败；管理后台 TypeScript/Vue 类型检查通过；后端健康检查为 `UP`；完整交易闭环通过；串行执行 14 项商品交易对账全部通过，18 个上架商品与小程序商品 ID 完全一致。交易造数与库存对账脚本不能并行使用同一数据库，后续 CI 必须串行或使用隔离库。
- 上线阻断：生产微信支付、退款和快递 100 仍只有代码实现与 Mock 验收，没有客户商户凭据下的小额实单证据；会员模块虽按要求暂缓，但小程序和后台入口仍公开，黄金会员展示未实现的折扣、优先发货和优惠券权益。
- 上线阻断：会员后台分页直接返回 `MemberUserDO`，会把 `openid`、`unionid`、`sessionKey` 等字段序列化给管理端；更新接口直接接收并覆盖 DO，存在敏感字段泄露和越权字段写入风险。暂缓期间应关闭入口和接口，启用前改为专用 VO 与字段白名单。
- 上线阻断：个人资料头像调用不存在的 `upload/image`，上传失败后仍把 `wxfile://` 或临时路径写入数据库；资料页换绑手机号未提交 `privacyAccepted`，与后端强校验冲突；意见反馈页面调用的 `feedback/save` 没有后端接口。
- 企业后台残缺：已有后端路径级 RBAC 和操作日志落库，但没有管理员账号、角色权限、修改密码、登录日志、操作日志、库存流水、支付对账和退款异常任务页面；静态菜单与业务按钮也没有按返回权限裁剪。
- 商品运营残缺：图片只能手填 URL，没有对象存储上传和素材库；缺少批量导入导出、批量上下架/调价/调库存、库存盘点与预警、发布审核和定时上架。现有单库存池适合单仓基础商城，不支持多仓、采购、供应商或 WMS/ERP。
- 交易运营残缺：优惠券与会员折扣实际始终为零，运费仅为全局门槛和固定金额，物流仅支持整单单包裹；缺少区域运费模板、拆单多包裹、发票、订单导出/打印、批量发货、日终资金对账报表和异常告警工作台。
- 工程交付残缺：仓库没有 CI 工作流，`docker-compose.yml` 明确是默认密码、Mock 支付退款和开发 profile 的本地环境，且未编排管理端；已有健康与基础 metrics，但缺少集中日志、Trace ID、Prometheus/告警规则、自动备份恢复演练、性能压测和生产发布回滚流水线。小程序工程也没有可在 CI 中直接执行的测试、类型检查和构建脚本。
- API 规范残缺：部分小程序写接口仍使用无方法限制的 `@RequestMapping`，帮助内容为代码内静态数据；企业交付前需统一 GET/POST 语义、请求 VO 校验和可运营内容数据源。

## 2026-08-13 企业级完善补充报告与实施计划

- 新增企业级完善补充报告，完整定义当前已闭环能力、7 个 P0 上线阻断、12 个 P1 企业运营与工程交付项、P2 增强能力、数据与安全强制规则、自动验收矩阵和生产发布门禁。
- 明确本轮基础交付边界为单商户、单库存池、整单单包裹；多仓、多包裹、WMS/ERP、区域运费、发票和优惠营销需要客户业务规则后进入增强版。
- 会员权益继续暂缓；阶段 A 仅关闭会员与黄金卡公开入口、封闭敏感接口和残缺资料编辑，不在本轮实现会员折扣、优惠券或付费会员。
- 新增六阶段实施计划，后续开发严格按 A 公开能力收口、B 权限审计、C 商品库存运营、D 资金工作台、E 工程运维、F 真实渠道验收顺序执行。

## 2026-08-13 企业交付阶段 A：公开能力收口

- 小程序已移除会员中心、黄金卡和旧手机号绑定页注册；个人中心不再展示未交付会员权益，个人资料改为只读并脱敏显示手机号。
- 服务端新增 `member.features` 开关，开发与生产默认关闭会员权益和资料写入；生产配置门禁会拒绝将这两项未交付能力开启。会员资料写接口默认返回 403，并拒绝 `wxfile://` 与临时头像地址。
- 管理后台已移除会员菜单和旧会员编辑页面；评论管理归入商品管理，新增“内容管理 / 用户反馈”处理页面。会员查询仅返回专用脱敏 VO，不再返回微信身份凭据，写入口已关闭。
- 反馈从小程序真实提交到 `member_feedback`，具备长度、联系方式、十分钟频率和重复提交校验；后台可查看、筛选和记录处理备注。新增迁移 `V20260813_01`、`V20260813_02`，本地 `shop` 数据库已升级至最新版本。
- 新增小程序 API 路由契约脚本，已校验 60 个已使用 API 与 116 条后端路由；方法与参数级 OpenAPI/CI 门禁留待阶段 E02 实现。
- 验收通过：后端测试 87 个零失败（原 83 个加本轮 4 个）；管理后台类型检查与生产构建通过；隔离数据库迁移及重放通过；交易闭环和 14 项商品、订单、支付、退款、库存一致性对账通过。
- 当前终端仅安装 JDK 24，仓库正式目标为 Java 25；验收使用 `-Dmaven.compiler.release=24` 进行兼容编译与测试。交付/CI 环境仍必须安装 JDK 25 后按仓库默认命令复验。

## 2026-08-13 企业交付阶段 B：账号、权限与审计中心

- 管理后台新增管理员账号、角色权限、登录日志、操作日志和当前账号修改密码页面；支持管理员创建、启停、解锁、重置密码、强制下线，角色创建、编辑和启停。
- 服务端将账号状态、密码与角色权限变更统一收口为 Token 失效操作，且保护系统最后一个启用超级管理员不可被降权或停用。
- 建立超级管理员、商品运营、订单客服与售后审核四类岗位；前端菜单和业务操作按权限裁剪，服务端按 URL 与 HTTP 方法执行最终 403 鉴权。
- 操作审计仅记录白名单业务编号，不记录密码、令牌或完整请求体；支持按管理员、路径、业务编号和结果筛选，登录与操作日志均保持只读。
- 修复历史环境中迁移记录已写入但 `business_ref` 字段漏建的问题：迁移脚本改为文件方式执行并校验退出码，新增 `V20260813_07` 可重复结构修复迁移；生产迁移门禁同步升级。
- 验收通过：后端 87 个测试、管理后台类型检查和生产构建、隔离空库全量迁移与重放、完整交易闭环、14 项商品交易一致性对账、四类岗位实际 API 最小权限以及审计业务关联核验。

## 2026-08-16 远端代码同步

- 已将本地 `main` 快进同步到 `origin/main` 的 `8b717d9`，新增远端内容包括状态开关修复与营销模块（优惠券、满减、包邮规则）。
- 拉取前已将本地未提交改动备份到 stash；恢复时仅 `shop-miniapp/utils/api.js` 冲突，已合并为本地真实反馈接口 `feedback/submit` 加远端优惠券/满减接口映射。

## 2026-08-16 订单与售后 Issue 复核关闭

- 已按 GitHub Issue #33 原始验收项复核订单管理：列表筛选、详情、发货与物流查看均已实现，并关闭 Issue #33。
- 已按 GitHub Issue #34 原始验收项复核售后管理：申请列表、详情、同意/拒绝、退款状态与后续退货收货/同步能力均已实现，并关闭 Issue #34。
- 验证通过：管理后台 `corepack pnpm typecheck`；交易模块相关 20 个订单、物流、售后测试在本机 JDK 24 兼容参数下通过。

## 2026-08-16 v1.0 客户交付版计划建立

- 新增最终交付总计划 [v1.0 客户交付版.md](plans/v1.0%20客户交付版.md)，将客户可运营、真实资金物流、生产部署、CI 门禁、权限审计、监控告警、微信提审和交付文档统一收口到一个版本目标。
- 明确 v1.0 不再扩展会员、分销、积分、拼团、多商户、多仓、多包裹、WMS/ERP、发票、CRM 和报表大屏，避免交付范围无限扩张。
- v1.0 后续实施拆为 20 个 P0 交付项：生产配置、对象存储、商品图片、商品导入导出、批量运营、库存工作台、运费配置、订单运营、支付异常、退款异常、日终对账、权限矩阵、审计补齐、CI 契约、生产部署、可观测性、小程序提审、真实支付退款、真实物流和客户交付文档。

## 2026-08-16 v1.0 第一阶段交付基座首批实施

- 新增 `application-staging.yml`，并将生产配置校验和数据库迁移门禁扩展到 `prod` 与 `staging` 双 profile；生产/预发布启动会校验数据库、Redis、微信小程序、微信支付、快递 100、CORS、外部访问地址、Mock 开关和默认管理员密码。
- 生产配置新增 `app.external-base-url`，微信支付回调和外部服务地址要求使用 HTTPS；数据库必需迁移版本推进到营销模块 `20260815_01`。
- 新增基础门禁脚本：Secret 扫描、生产配置静态检查、后端 API 契约基线检查和 v1.0 聚合 CI 脚本；小程序 API 契约脚本和数据库迁移脚本路径改为跨平台写法。
- 新增 GitHub Actions `v1-delivery.yml`，覆盖 Secret/配置、前后端 API 契约、后端测试、管理后台类型检查与构建、数据库迁移门禁。
- 新增生产交付模板：`.env.prod.example`、`docker-compose.prod.yml`、`deploy/nginx/shop.conf.template`、生产部署与回滚手册、运维手册、客户验收清单和 MySQL 备份脚本；真实 `.env.prod`、密钥、证书目录已加入 `.gitignore`。
- 验证通过：`verify-secret-scan.ps1`、`verify-production-config.ps1`、`verify-backend-api-contract.ps1`、`verify-miniapp-api-contract.ps1`、`verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`、生产 compose 配置解析、后端 `mvn -pl shop-server -am test "-Dmaven.compiler.release=24"`、管理后台 `corepack pnpm typecheck` 和 `corepack pnpm build`。
- 未完成验收：本机 Docker Desktop 当前未启动，`verify-db-migration.ps1` 无法连接 `shop-mysql`，数据库空库迁移与重放需在 Docker 启动后复验；真实微信支付、退款、物流仍需客户正式资料。

## 2026-08-16 v1.0 P0-02 对象存储与素材库

- 新增后台素材库后端能力：`material_asset` 表、素材上传/分页/引用查询/删除接口、`MaterialFileStorageService` 存储抽象、本地开发存储和生产服务器挂载文件服务。
- 图片上传已校验扩展名、MIME、大小和文件头；服务端按日期和 UUID 重写对象键，不信任客户端文件名；图片宽高、大小、业务类型、上传管理员和引用数会记录入库。
- 删除素材前实时检查商品分类、商品 SPU 主图/轮播图、SKU 图、Banner、频道、品牌、专题引用；已引用素材拒绝删除并返回引用关系，未引用素材软删除并清理文件。
- 生产/预发布新增素材存储环境变量和启动门禁，要求 `MATERIAL_STORAGE_PROVIDER=mounted`、公开地址使用 HTTPS；生产 Docker 编排将后端写入目录挂载给 Nginx 只读发布 `/uploads/material/`。
- 管理后台新增“商品管理 / 素材库”页面，支持上传 JPG/PNG/WebP、图片预览、按业务类型/上传人/上传时间/关键词筛选、复制 URL、查看引用和删除未引用素材；权限码为 `material:manage`，已授权超级管理员和商品运营。
- 新增素材库单元测试，覆盖合法图片落盘入库、伪造图片拒绝、扩展名/MIME/文件头不一致拒绝、被引用素材拒删；数据库必需迁移版本推进到 `20260816_01`。
- 验证通过：Secret 扫描、生产配置静态校验、后端 API 契约基线校验、小程序 API 契约校验、`verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`、生产 compose 配置解析、后端 `mvn -pl shop-server -am test "-Dmaven.compiler.release=24"`、商品模块 `mvn -pl shop-module-product -am test "-Dmaven.compiler.release=24"`、管理后台 `corepack pnpm typecheck` 和 `corepack pnpm build`。
- 未完成验收：`verify-db-migration.ps1` 仍因本机 `shop-mysql` 容器 60 秒内未就绪而失败，新增迁移 `V20260816_01__material_asset_schema.sql` 的空库迁移与重放需在 Docker/MySQL 就绪后复验；商品表单内嵌上传/素材选择属于下一项 P0-03。

## 2026-08-16 v1.0 P0-03 商品图片上传与素材选择

- 后端商品主图、轮播图、详情图、SKU 图片和分类图标统一接入素材 URL 校验；保存、SKU 保存、分类创建/更新/删除、商品删除后刷新素材引用计数，替换或删除图片后引用数会自动释放。
- 图片 URL 保存规则升级为“素材库或配置白名单”策略；拒绝 `wxfile://`、`file://`、`http://tmp/` 和非白名单外链；开发环境允许本地素材服务、Picsum/Unsplash/Example 测试图，生产/预发布通过 `MATERIAL_ALLOWED_URL_PREFIXES` 显式配置。
- 管理后台新增通用 `MaterialImagePicker`，支持上传 JPG/PNG/WebP、选择素材、预览、删除、多图排序和上传失败原因提示；商品表单已接入主图、轮播图、详情图和 SKU 图，分类表单已接入分类图标。
- 小程序新增统一图片兜底工具，商品详情、首页、分类、搜索、新品、热销、购物车、结算、订单、收藏、足迹、品牌、专题和评论图片均会过滤临时/开发机路径，并在加载失败时回退品牌兜底图。
- `v1.0 客户交付版.md` 已将 P0-03 和 P0-02 小程序图片验收项标记完成；下一步进入 P0-04 商品导入导出。
- 验证通过：商品模块干净测试 `mvn -pl shop-module-product -am clean test "-Dmaven.compiler.release=24"`，共 38 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；小程序 API 契约校验 63 个已使用 API 与 120 条后端路由；Secret 扫描、生产/预发布配置静态校验、后端 API 契约基线校验和 `git diff --check`。

## 2026-08-16 v1.0 P0-04 商品导入导出

- 后端新增商品导入导出服务和管理端接口，支持 CSV 模板下载、导入试运行、正式导入、按名称/分类/上下架状态/创建时间导出商品数据。
- 商品导入校验商品名称、分类、SKU 编码、售价、库存、上下架状态和图片引用；错误结果返回具体行号、错误列和错误原因，试运行不写入数据库。
- 商品 SKU 新增运营编码 `sku_code` 字段，初始化 SQL、增量迁移和生产/预发布迁移门禁已推进到 `20260816_02`；后台手工维护 SKU 时同步做编码格式和全局唯一校验。
- 管理后台商品列表新增下载模板、导入商品和导出商品入口；导入弹窗支持上传 CSV、展示预校验汇总、错误明细和确认导入，导出具备处理中与完成提示。
- 正式导入走管理端受保护接口，统一进入后台操作审计；新增单元测试覆盖模板生成、错误行定位、重复 SKU、试运行不落库、20 个商品导入和导出创建时间字段。
- 验证通过：商品模块 `mvn -pl shop-module-product -am test "-Dmaven.compiler.release=24"`，共 43 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验和 `verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`。
- 未完成复验：本机 Docker Desktop 未启动，Docker Engine 管道不可用，`verify-db-migration.ps1` 无法连接 `shop-mysql`，新增迁移 `V20260816_02__product_import_export_sku_code.sql` 的空库迁移与重放需在 Docker 启动后复验。

## 2026-08-16 v1.0 P0-05 商品批量运营

- 后端新增商品批量运营服务和管理端接口，支持批量上架、下架、调整分类、调整排序、固定金额或百分比批量调价、批量调库存。
- 批量操作按商品逐项返回成功、失败和失败原因；写操作要求 `confirmCount` 与选择商品数一致，避免误操作范围漂移。
- 批量调价必须先走预览接口，预览展示调整前后价格；正式调价更新 SKU 价格，订单后续结算读取新 SKU 价格。
- 批量调库存按选中商品下所有 SKU 调整，复用 `ProductAdminService.saveSkus` 写入 `product_stock_log`，并强制填写 4 至 200 字库存调整原因。
- 管理后台商品列表支持多选，新增批量上下架、分类、排序、调价、调库存入口；操作完成后展示逐项结果，商品管理权限不足时页面和接口均受现有 `product:manage` 权限保护。
- 新增批量运营单元测试，覆盖确认数量校验、调价预览不落库、调库存调用 SKU 保存路径和缺失商品逐项失败。
- 验证通过：商品模块 `mvn -pl shop-module-product -am test "-Dmaven.compiler.release=24"`，共 47 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验和 `verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`。
- 未完成复验：Docker Desktop 仍未启动，数据库迁移门禁仍需在 Docker Engine 可用后补跑；P0-05 本身未新增迁移。

## 2026-08-16 v1.0 P0-06 库存工作台与库存流水

- 后端新增库存工作台接口，支持按商品名称、SKU 编码/SKU ID、库存状态和低库存筛选 SKU，并展示当前库存、可售库存、锁定库存、预警库存和状态。
- `product_sku` 新增 `warning_stock`，初始化 SQL、增量迁移和生产/预发布迁移门禁推进到 `20260816_03`。
- 支持设置 SKU 预警库存、人工增减库存；人工调整强制 4 至 200 字原因，使用乐观条件更新并写入 `product_stock_log`。
- 库存流水可按 SKU、SPU、业务单号查询；库存对账接口按 SKU 当前库存和流水合计识别差异。
- 管理后台新增“商品管理 / 库存工作台”，支持低库存筛选、设置预警、人工调库存、查看流水和库存对账。
- 交易库存流水覆盖期初导入、商品导入/批量/人工调整、下单扣减、未支付关闭/取消回补、售后退款/退货收货回补；重复业务单号由 `product_stock_log` 唯一键和交易侧幂等保护。
- 验证通过：商品模块 `mvn -pl shop-module-product -am test "-Dmaven.compiler.release=24"`，共 50 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验和 `verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`。
- 未完成复验：Docker Desktop 未启动，数据库迁移门禁仍需在 Docker Engine 可用后补跑；新增迁移 `V20260816_03__inventory_workbench_warning_stock.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-07 运费配置与订单金额快照

- 全局运费规则升级为启用状态、基础运费、免邮门槛、生效时间、停用时间完整配置；`marketing_shipping_rule` 新增 `start_time`、`end_time`，初始化 SQL、增量迁移和生产/预发布迁移门禁推进到 `20260816_04`。
- 运费优先级明确为：启用且在有效期内的数据库全局运费规则优先，按生效时间和 ID 最新规则胜出；规则内达到免邮门槛时运费为 0；无生效规则时回退 `trade.freight.*` 配置。
- 结算页和下单接口继续复用同一个 `MarketingShippingService`，订单落库时固化商品金额、运费金额、优惠金额、订单金额和实付金额，后续运费或优惠规则变更不影响历史订单。
- 管理后台“营销管理 / 包邮规则”升级为运费配置页，支持新增、编辑、启用、停用、生效窗口、当前生效规则展示和变更记录抽屉。
- 运费规则变更记录复用后台操作审计 `sys_operation_log`，新增页面按运费规则接口和规则 ID 查询新增、编辑、启停操作。
- 小程序结算页展示商品金额、优惠金额、运费、实付金额；订单详情补充优惠金额行，并继续展示下单时运费和实付金额快照。
- 验证通过：交易模块 `mvn -pl shop-module-trade -am test "-Dmaven.compiler.release=24"`，交易 89 个测试零失败且依赖商品 50 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验和 `verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；新增迁移 `V20260816_04__shipping_rule_effective_window.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-08 订单导出、批量发货与拣货单

- 后端新增订单运营服务，支持按订单号、订单状态、支付状态、用户 ID、手机号前缀和下单时间范围导出 CSV；导出字段覆盖订单、商品、SKU、数量、收货人、手机号、地址、商品金额、运费、优惠、实付金额、支付状态、发货状态和物流信息。
- 订单导出按权限脱敏：超级管理员或具备 `trade:order-export-sensitive` 权限可导出完整手机号和地址，订单客服等普通运营导出时手机号和地址自动脱敏。
- 新增批量发货模板下载和 CSV 导入接口，逐行校验订单号、待发货状态、物流公司、物流编码和物流单号；正式导入复用单订单发货状态机，写订单日志并由后台操作审计记录接口操作。
- 订单表新增 `admin_remark` 内部备注字段，只在管理后台订单详情、发货单中展示；小程序用户订单详情不会返回该字段。
- 管理后台订单列表新增导出、批量发货、拣货单打印和发货单打印入口；批量发货弹窗支持模板下载、CSV 文件选择、预校验、正式导入和错误行展示。
- 后端提供发货单数据接口和拣货单数据接口；前端打印窗口对业务文本做 HTML 转义，避免打印内容注入。
- 数据库必需迁移版本推进到 `20260816_05`，新增迁移 `V20260816_05__order_operation_delivery_tools.sql`，同步补齐内部备注字段和订单运营权限。
- 验证通过：交易模块 `mvn -pl shop-module-trade -am test "-Dmaven.compiler.release=24"`，交易 91 个测试零失败且依赖商品 50 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验和 `verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；新增迁移 `V20260816_05__order_operation_delivery_tools.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-09 支付异常工作台

- 后端新增支付异常工作台服务和管理端接口，支持支付单按支付单号、订单号、状态、创建时间筛选，并展示本地支付状态、最近微信查单状态、支付金额、关联订单、回调记录和异常处理记录。
- `pay_order` 新增最近微信查单状态、微信金额和同步说明字段；新增 `pay_exception` 支付异常表，记录异常编码、异常原因、本地状态、微信状态、金额、处理人、处理时间和处理备注。
- 人工同步复用微信支付查单接口；微信已支付且本地待支付时可自动或人工同步修复为已支付，支付中超时、本地已关闭但微信已支付、回调验签失败、金额不一致和查单失败会进入异常列表。
- 金额不一致只记录异常，不会自动标记支付成功；后台没有任何修改支付金额入口。
- 支付回调验签或解析失败除写入 `pay_notify_failure_log` 外，也同步写入支付异常工作台，避免运营只能依赖开发查库。
- 管理后台“交易管理 / 支付异常”新增异常列表与支付单列表，支持查看详情、人工同步和处理异常；操作按钮按 `trade:payment-sync`、`trade:payment-handle` 控制。
- 新增财务角色 `FINANCE`，授予登录会话、支付查看、人工同步和异常处理权限；超级管理员同步拥有支付异常工作台权限。
- 定时支付对账任务升级为调用支付异常工作台扫描逻辑，自动处理可修复状态并沉淀不可自动修复异常。
- 数据库必需迁移版本推进到 `20260816_06`，新增迁移 `V20260816_06__payment_exception_workbench.sql`，数据库门禁同步断言支付异常表、查单状态字段和财务权限。
- 验证通过：交易模块 `mvn -pl shop-module-trade -am test "-Dmaven.compiler.release=24"`，交易 93 个测试零失败且依赖商品 50 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；后端 API 契约基线校验。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；新增迁移 `V20260816_06__payment_exception_workbench.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-10 退款异常工作台

- 后端新增退款异常工作台服务和管理端接口，支持退款单按退款单号、售后单号、订单号、状态和创建时间筛选，并可切换仅看异常或全部退款。
- `trade_after_sale` 新增退款渠道状态、异常编码、异常说明、异常处理状态、处理备注、处理人和处理时间字段；数据库必需迁移版本推进到 `20260816_07`。
- 退款详情展示本地退款状态、渠道状态、退款金额、关联售后/订单、任务执行次数、最近执行时间、下次执行时间、占用截止时间和最近失败原因；当前没有真实退款回调表时，页面保留回调记录区并展示为空记录。
- 人工同步复用现有微信退款查询能力和可靠退款执行器；退款中会强制执行一次查询/退款任务，已退款但渠道未成功会标记异常。
- 自动识别退款失败、退款处理中超时、本地成功但渠道未成功、退款查询失败和重试耗尽；可重试状态包括退款失败、退款处理中和重试耗尽，不可自动修复的状态由人工处理备注关闭。
- 人工重试会先校验支付单、原支付金额和剩余可退金额，再把售后单恢复为退款处理中并交给 `TradeRefundExecutionService`，继续使用现有幂等商户退款单号防止重复退款。
- 管理后台“交易管理 / 退款异常”新增列表、详情抽屉、人工同步、人工重试和异常处理入口，操作按钮按 `trade:refund-sync`、`trade:refund-retry`、`trade:refund-handle` 控制。
- 新增退款工作台权限：财务角色具备退款查看、同步、重试和处理权限；售后审核具备退款查看、同步和重试权限；超级管理员具备全部权限。
- 验证通过：交易模块 `mvn -pl shop-module-trade -am test "-Dmaven.compiler.release=24"`，交易 93 个测试零失败且依赖商品 50 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；新增迁移 `V20260816_07__refund_exception_workbench.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-11 日终对账与差异处理

- 后端新增日终对账工作台服务和管理端接口，支持按日期生成对账批次、查看批次详情、分页查看差异、导出 CSV 和人工处理差异。
- 新增 `trade_reconcile_batch` 对账批次表与 `trade_reconcile_difference` 对账差异表，记录本地支付、退款、净收入，渠道支付、退款、净收入，手续费、微信交易账单地址、资金账单地址、触发人和执行说明。
- 对账差异类型覆盖平账、本地多、微信多、金额不一致、状态不一致、缺少关联订单；差异处理会记录处理人、处理时间和处理备注。
- 微信支付服务新增交易账单和资金账单下载地址获取能力；生产商户权限未开通或微信支付未启用时，对账仍可使用本地支付/退款与已同步渠道状态生成可导出的财务结果。
- 新增定时日终对账任务 `TradeDailyReconcileJob`，可通过 `trade.reconcile.job-enabled=true` 启用，默认每日 02:30 对前一日执行对账。
- 管理后台“交易管理 / 日终对账”新增批次列表、汇总面板、差异明细、指定日期手动生成、CSV 导出和差异处理入口；操作按钮按 `trade:reconcile-trigger`、`trade:reconcile-export`、`trade:reconcile-handle` 控制。
- 新增对账权限：财务角色具备日终对账查看、手动触发、导出和差异处理权限；超级管理员同步具备全部对账权限。
- 数据库必需迁移版本推进到 `20260816_08`，新增迁移 `V20260816_08__daily_reconciliation_workbench.sql`，数据库门禁同步断言对账表和财务角色权限。
- 验证通过：交易模块 `mvn -pl shop-module-trade -am test "-Dmaven.compiler.release=24"`，交易 93 个测试零失败且依赖商品 50 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验和 `verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；新增迁移 `V20260816_08__daily_reconciliation_workbench.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-12 角色权限矩阵复核

- 新增 v1.0 标准只读角色 `READONLY`，授予经营看板、商品、内容、素材、营销、反馈、订单、售后、支付、退款和对账的只读权限，明确剥离所有业务写权限、订单敏感导出和对账导出权限。
- 收紧订单运营权限：`trade:order-export` 改为仅匹配 `/admin-api/trade/order/export`，批量发货权限覆盖模板下载和导入接口，发货单、拣货单打印拆成独立权限码。
- 补齐营销只读/管理权限、商品只读、内容只读、素材只读和反馈只读权限；商品运营仅具备商品、素材、营销、内容和反馈运营权限，不再获得财务对账权限。
- 订单客服保留订单查看、详情、发货、物流、备注、导出、批量发货、发货单和拣货单权限，但不具备商品管理权限；财务保留支付、退款和对账权限，明确剥离发货与商品/内容/素材/营销管理权限。
- 管理后台路由权限已按读写分离复核，商品、分类、库存、素材、内容、营销、反馈和订单页面的新增、编辑、删除、状态变更、批量操作、发货、备注、导出和打印按钮按权限显示。
- 后端管理接口继续由 `AdminSecurityFilter` 基于数据库角色权限逐请求校验；禁用账号、修改用户角色、修改角色权限、禁用角色、强制退出和重置密码均会删除 Redis Token，旧 Token 失效。
- 数据库必需迁移版本推进到 `20260816_09`，新增迁移 `V20260816_09__rbac_v1_permission_matrix.sql`，数据库门禁新增只读角色、岗位越权和敏感导出断言。
- 验证通过：`mvn -pl shop-server -am test "-Dmaven.compiler.release=24"`，商品 50 个、会员 4 个、交易 93 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验、`verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration` 和 `git diff --check`。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；新增迁移 `V20260816_09__rbac_v1_permission_matrix.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-13 高风险操作审计补齐

- 后台操作审计从“请求落库”升级为“高风险业务审计”：`sys_operation_log` 新增操作人角色快照、操作类型、高风险标记、User-Agent、变更前关键字段摘要和变更后关键字段摘要。
- `AdminSecurityFilter` 统一识别高风险操作，覆盖创建/禁用管理员、重置密码、修改角色权限、上传/删除素材、新建或改价商品、批量调价、批量上下架、人工/批量调库存、修改运费或包邮规则、创建/停用优惠券和满减、发货、批量发货、售后同意/拒绝/退货收货、人工同步支付/退款、处理支付/退款异常、标记对账差异、导出订单和导出对账。
- 高风险审计按业务对象尽量记录变更前后快照：管理员、角色、素材、商品、SKU 库存、优惠券、满减、运费规则、订单、售后、支付单、支付异常和对账差异均有关键字段摘要；无法拿到新实体 ID 的创建类操作回退为脱敏请求摘要。
- 审计日志不记录完整请求体；请求摘要只采集白名单字段，并对 password、token、secret、session、key、certificate、手机号、地址、openid 等敏感字段做屏蔽或不采集。
- 系统审计页新增操作类型、高风险筛选，列表展示风险标记、操作类型和业务编号，展开行可查看角色快照、User-Agent、变更前摘要和变更后摘要。
- 审计日志后台仍只有查询接口，无更新或删除接口；失败请求、403 权限拒绝和业务异常响应也会记录操作结果与失败原因。
- 数据库必需迁移版本推进到 `20260816_10`，新增迁移 `V20260816_10__high_risk_operation_audit_fields.sql`，数据库门禁新增审计字段和查询索引断言。
- 验证通过：`mvn -pl shop-server -am test "-Dmaven.compiler.release=24"`，商品 50 个、会员 4 个、交易 93 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验、`verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration` 和 `git diff --check`。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；新增迁移 `V20260816_10__high_risk_operation_audit_fields.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-16 可观测性与告警

- 后端统一新增 Request ID 过滤器：每个请求自动生成或透传 `X-Request-Id`，响应头返回同名标识，并通过 MDC 写入日志格式。
- 交易关键链路补齐业务日志：下单、库存不足、订单支付成功、订单关闭、微信支付回调、微信支付外部接口调用、退款执行和日终对账均记录订单号、支付单号、售后单号、用户 ID、处理结果、耗时和错误码等排障字段。
- 日志继续遵守脱敏边界：外部接口日志不输出 openid、sessionKey、Token、证书路径、手机号或地址；微信商户号等查询参数在接口路径日志中屏蔽。
- 新增 `sys_observability_alert` 告警事件表和 `sys_job_execution_metric` 定时任务指标表，数据库必需迁移版本推进到 `20260816_11`，数据库门禁同步断言运行告警表、任务指标表和运行监控权限。
- 后端新增运行监控接口 `/admin-api/trade/observability/**`，返回数据库/Redis 健康状态、核心交易指标、当前告警、任务执行结果和按订单号聚合的订单链路追踪。
- 告警覆盖数据库不可用、Redis 不可用、支付回调失败、退款回调或同步失败、支付异常积压、退款异常积压、对账差异和任务连续失败。
- 管理后台“交易管理 / 运行监控”新增健康状态、核心指标、当前告警、定时任务和订单链路追踪页面；财务、客服、只读账号和超级管理员可查看。
- 验证通过：`mvn -pl shop-server -am test "-Dmaven.compiler.release=24"`，商品 50 个、会员 4 个、交易 93 个测试零失败；管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`；Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、后端 API 契约基线校验、`verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration` 和 `git diff --check`。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；新增迁移 `V20260816_11__observability_alerts.sql` 的空库迁移与重放尚未本机复验。

## 2026-08-16 v1.0 P0-17 小程序提审代码准备

- 新增小程序“售后政策”页面，并在“我的”和“账号设置”中提供入口；隐私政策、用户协议、售后政策和在线客服入口已形成提审所需的基础用户协议链路。
- 小程序生产环境收到后端 `mockPay=true` 时不会进入模拟支付弹窗，改为直接提示支付暂不可用；开发态模拟支付文案不再出现“开发环境”字样。
- 清理会进入提审包的调试输出：`App.vue`、`main.js` 和 `uParse` 组件不再输出 `console.log`。
- 新增 `docs/acceptance/v1.0-miniapp-review-checklist.md`，整理客户 AppID、合法域名、隐私保护指引、客服能力、体验版/正式版 API 域名、iOS/Android 真机回归和提审资料归档清单。
- 新增 `scripts/verify-miniapp-review-readiness.ps1` 并纳入 `verify-ci.ps1`，自动校验隐私/协议/售后页面、客服入口、隐私检查开关、合法域名检查、模拟支付生产防线和调试输出。
- 验证通过：`scripts/verify-miniapp-review-readiness.ps1`、小程序 API 契约校验、`verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration` 和 `git diff --check`。
- 待客户资料与人工验收：客户正式小程序 AppID、微信后台 request/upload/download 合法域名、客服后台开通、iOS 与 Android 真机核心链路、微信体验版上传和提审资料归档。

## 2026-08-16 v1.0 P0-18 真实微信支付退款验收代码侧收口

- 微信退款请求新增独立 `notify_url`，生产/预发布环境新增并强制校验 `WECHAT_PAY_REFUND_NOTIFY_URL`；未配置 HTTPS 退款回调地址时生产/预发布禁止启动。
- 后端新增 `/app-api/pay/wechat/refund-notify`，支持微信退款通知验签、时间戳防重放、AES-GCM 解密、商户号校验、支付单号校验、售后单号校验、退款单号校验和退款金额校验。
- 新增 `refund_notify_log` 与 `refund_notify_failure_log`，退款通知按 `notification_id` 唯一约束处理，重复通知不会造成订单、支付单或售后单重复累计退款。
- 退款通知状态接入现有可靠退款状态机：`SUCCESS` 落已退款，`PROCESSING` 保持退款处理中并继续同步，`ABNORMAL`/`CLOSED` 落退款失败并进入退款异常工作台。
- 退款异常详情页从空回调记录升级为展示退款通知流水和失败审计；运行监控的退款失败指标、退款回调告警和订单链路追踪同步展示退款回调记录。
- 新增 `docs/acceptance/v1.0-wechat-pay-refund-acceptance.md`，归档客户商户资料、环境变量、小额实单支付/退款/失败/幂等验收用例和核对 SQL。
- 数据库必需迁移版本推进到 `20260816_12`，新增迁移 `V20260816_12__refund_notify_audit.sql`，数据库门禁同步断言退款通知流水、失败审计和通知 ID 幂等索引。
- 验证通过：`mvn -pl shop-server -am test "-Dmaven.compiler.release=24"`，商品 50 个、会员 4 个、交易 93 个测试零失败；后端 API 契约基线校验、Secret 扫描、生产/预发布配置静态校验、小程序 API 契约校验、小程序提审准备校验、`verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration` 和 `git diff --check`。
- 未完成复验：Docker Engine 管道仍不可用，数据库迁移门禁仍需在 Docker Desktop 启动后补跑；客户正式 AppID、商户号、证书、API v3 Key、支付回调域名、退款回调域名和商户平台协作人到位后，才能执行真实小额支付/退款实单验收。

## 2026-08-16 v1.0 P0-19 真实物流验收代码侧收口

- 复核现有快递 100 正式 Provider：生产/预发布默认 `trade.logistics.provider=kuaidi100`，并强制通过环境变量注入 `KUAIDI100_CUSTOMER` 和 `KUAIDI100_KEY`。
- 后台发货物流公司下拉与后端快递 100 编码保持一致，覆盖顺丰、中通、圆通、韵达、极兔、申通、京东物流和邮政 EMS；后台物流单号输入长度收敛为 32 位，与后端校验一致。
- 小程序订单详情新增物流轨迹列表展示；订单列表和订单详情的物流弹窗会展示最新轨迹，查询失败时展示后端 `queryMessage`。
- 后台物流详情在轨迹为空且存在查询提示时展示告警提示，避免快递 100 不可用时页面只有空时间线。
- 新增 `docs/acceptance/v1.0-logistics-acceptance.md`，归档客户快递 100 资料、真实单号、前后台轨迹展示、失败兜底、缓存策略和核对 SQL。
- 新增 `scripts/verify-logistics-readiness.ps1` 并纳入 `verify-ci.ps1`，自动校验快递 100 生产配置、前后端物流公司编码一致性、发货校验、30 分钟缓存、失败提示和前端轨迹展示。
- 验证通过：`scripts/verify-logistics-readiness.ps1`、管理后台 `corepack pnpm typecheck` 与 `corepack pnpm build`、小程序 API 契约校验、`verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration` 和 `git diff --check`。
- 待客户资料与人工验收：快递 100 正式 customer/key、客户常用物流公司清单和至少 1 个真实可查询物流单号到位后，才能执行真实物流查询和真机验收。

## 2026-08-16 v1.0 P0-20 客户交付文档侧收口

- 新增 `docs/delivery/v1.0-customer-delivery-guide.md`，形成客户交付手册，覆盖生产部署、回滚方案、运维巡检、数据库备份恢复、管理后台使用手册、商品导入模板说明、发货导入模板说明、微信支付配置说明、快递 100 配置说明、小程序提审资料清单、客户验收清单、CI 执行记录、已知限制和 v1.0 发布说明。
- 新增 `docs/delivery/v1.0-final-acceptance-report.md`，形成最终验收报告模板，覆盖环境验收、用户交易链路、商品运营链路、订单履约链路、售后退款链路、财务对账链路、安全权限、监控运维、CI 门禁、已知限制确认和客户签收结论。
- 新增 `scripts/verify-delivery-docs.ps1` 并纳入 `scripts/verify-ci.ps1`，自动校验客户交付手册、最终验收报告和小程序/支付退款/物流专项验收模板是否齐全。
- 文档侧已收口；最终验收报告中的生产服务地址、管理后台地址、小程序体验版二维码、初始超级管理员账号交付方式、真实支付退款物流证据和客户签字，仍需客户资料、生产环境和人工验收后填写。

## 2026-08-16 v1.0 P0-01/P0-14/P0-15 交付基座补强

- 管理后台新增 `VITE_ADMIN_API_BASE_URL`，开发环境继续走 Vite 代理，预发布/生产可通过 HTTPS 地址注入或同域 Nginx 反代；新增 `scripts/verify-admin-production-readiness.ps1` 校验生产 API 注入、正式文案、错误脱敏和只检查不改写的 lint 脚本。
- 管理后台登录页取消默认 `admin/admin123` 预填，展示 `v1.0 客户交付版`；403/404/500 页面改为客户可接受的正式文案；HTTP 错误提示统一过滤接口路径、异常栈、SQL/JDBC、Token、密码和密钥。
- 小程序环境配置支持 `VUE_APP_ENV=staging/production`、`VUE_APP_STAGING_API_BASE_URL` 和 `VUE_APP_PROD_API_BASE_URL`，体验版和正式版强制 HTTPS；小程序 `toast` 统一脱敏，移除会员页残留调试输出和体验模式文案。
- 新增 `scripts/verify-miniapp-production-readiness.ps1`，校验小程序体验版/正式版 API 配置、错误脱敏和调试输出；新增 `scripts/verify-admin-permission-matrix.ps1`，校验后端管理端权限过滤器、RBAC 迁移和前端按钮/路由权限矩阵。
- 新增 `scripts/verify-dependency-audit.ps1`，提供 `-RunOnlineAudit` 在线依赖漏洞扫描入口；`verify-ci.ps1` 增加 `-RunTradeFlow`、`-RunCommerceConsistency`、`-RunAdminLint` 和 `-RunDependencyAudit` 重门禁开关。
- 生产部署、回滚、备份恢复文档已补充备份权限控制、恢复到测试库演练步骤、对象存储误删保护和重门禁执行说明；最终验收报告同步补充新增门禁和在线依赖审计记录项。
- 验证通过：`scripts/verify-admin-production-readiness.ps1`、`scripts/verify-admin-permission-matrix.ps1`、`scripts/verify-miniapp-production-readiness.ps1`、`scripts/verify-production-config.ps1`、`scripts/verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -SkipDbMigration`、管理后台 `corepack pnpm typecheck`、管理后台 `corepack pnpm build` 和 `git diff --check`。
- `v1.0 客户交付版.md` 已同步勾选支付/退款/对账异常后台处理、售后角色越权校验、production 配置校验和按订单号定位日志等本地已验证验收项。
- Docker Desktop 已后台启动，`shop-mysql` 与 `shop-redis` 已启动；本地 `shop` 开发库已执行最新增量迁移，`scripts/verify-db-migration.ps1` 已通过空库执行与迁移重放复验。
- 后端当前 jar 已启动并通过健康检查；`scripts/verify-trade-flow.ps1`、`scripts/verify-commerce-consistency.ps1` 和 `scripts/verify-ci.ps1 -SkipBackendTests -SkipAdminBuild -RunTradeFlow -RunCommerceConsistency` 已通过。
- HBuilderX 5.07 已通过 CLI 导入 `shop-miniapp` 并执行 `launch mp-weixin --compile true`，微信小程序端编译检查通过；体验版上传和真机回归仍需客户 AppID、微信开发者权限和设备。
- 未完成复验：`scripts/verify-dependency-audit.ps1 -RunOnlineAudit` 本机两次 15 分钟窗口均超时，已结束残留 Maven 审计进程；需在网络稳定或 CI 环境补跑并归档。

## 2026-08-17 本地验收环境启动

- 已启动 Docker Desktop，并基于当前源码重新构建、启动 `shop-mysql`、`shop-redis` 与 `shop-backend`；三个容器均为健康状态，端口分别为 `3307`、`6380`、`8085`。
- 已执行本地 `shop` 数据库增量迁移，迁移版本达到 `20260816_12`；修复了管理员登录前缺少 `failed_login_count` 字段的问题。
- 后端健康检查为 `UP`，商品分类接口返回成功且包含 15 个分类；管理后台已在 `http://127.0.0.1:8848` 启动，前端代理登录验证通过，管理员角色为 `SUPER_ADMIN`。
- 管理后台 `pnpm typecheck` 通过；Docker 后端镜像 Maven 全模块构建通过。Windows PowerShell 5 的 UTF-8 无 BOM 解析问题已修复，受影响门禁均已重新执行。
- HBuilderX 5.23 已重新导入当前 `shop-miniapp` 路径并完成微信小程序编译，微信开发者工具已启动；`unpackage/dist/dev/mp-weixin` 已生成 `project.config.json` 与 `app.json`。
- 当前会话已连接本地管理后台并完成登录、内容和图片运行态复验；真实微信支付、退款、物流和 iOS/Android 真机链路仍需客户正式资料与设备。
- README 已从 258 行精简为 116 行，移除过时阶段结论与重复操作说明，保留项目简介、核心能力、快速启动、验收入口和交付文档导航；全部相对链接检查通过。

## 2026-08-17 本地严格验收执行

- 新增 `docs/acceptance/v1.0-acceptance-execution-report-20260817.md`，按管理后台、微信小程序和正式交付前三段清单逐项标记“通过 / 部分通过 / 未通过 / 需要人力验收”，明确自动化验收与真实渠道、真机、生产环境和客户签署的边界。
- 本轮实际通过：本地管理员登录与数据看板加载、`scripts/verify-trade-flow.ps1`、`scripts/verify-db-migration.ps1`、管理后台 `corepack pnpm typecheck` 和 `corepack pnpm build`。
- 本轮发现 Windows PowerShell 5 将 UTF-8 无 BOM 中文脚本按本地代码页解析，导致多项门禁语法失败；现已补充 BOM 并完成复验。
- 管理后台写操作与越权矩阵、小程序 UI 与 iOS/Android 真机、正式 HTTPS、真实支付退款、快递 100、备份恢复/回滚、生产安全审计和客户签字继续保留为人力验收项。
- 后续页面实操补充：商品上下架并恢复成功；分类、SKU、库存、内容、交易、营销、运行监控、角色权限和审计日志页面均完成运行态巡检。商品/分类/频道失效图片及 Banner、频道、品牌、专题历史 `????` 数据已修复；商品导出仍未能捕获下载证据。
- HBuilderX 5.24 重新执行微信小程序编译成功；后端 `mvn -pl shop-server -am test "-Dmaven.compiler.release=24"` 全模块通过，商品 50 项、会员 4 项、交易 93 项测试均零失败。
- 后台问题修复完成：登录成功后改为固定跳转数据看板并确保按钮状态释放；新增 `V20260817_01` 定向修复早期内容乱码和 3 组失效图片地址，当前数据库失效引用计数为 0。
- 为 Windows PowerShell 5 下受影响的中文验收脚本补充 UTF-8 BOM；Secret、后台生产就绪、权限矩阵、小程序契约/生产/提审、物流、交付文档、后端契约和商业一致性 10 项门禁均复验通过。
- 管理后台角色权限补充运行态验收：临时创建商品运营、订单客服、售后审核、财务四类账号，本岗位读取均为 `200/0`，本岗位写请求可进入参数/业务校验，跨岗位写请求均被 `403/403` 拒绝；结合此前只读账号页面及 API 验证，A-12 本地验收通过，临时账号已全部清理。
- 商品写操作补充验收完成：新建商品并核对图片、价格、库存和上架状态，完成下架和删除；CSV 导入预校验 1 行有效、0 错误，成功新增 1 商品/1 SKU；导出页面成功提示已确认，但 Blob 下载文件内容仍需人工核对。全部验收商品均已清理。
- 素材上传实操发现并修复两项本地缺陷：安全配置放行 `/uploads/material/**` 匿名读取；本地 Docker 增加 `/app/material` 持久卷。上传图片在后端容器重启前后均返回 `200 image/png`，后台显示正常，测试素材已清理。
- 管理后台后续实操完成：Banner、频道、品牌、专题 CRUD 和专题关联商品；隔离订单查询、详情、备注、顺丰发货与待收货状态；隔离售后同意退款、拒绝及最终状态；优惠券、满减、停用包邮规则及变更记录；支付/退款异常人工处理和本地快照对账。全部隔离业务数据已清理。
- 权限实操补充：临时只读账号可读取 19 条商品，页面隐藏新增/删除按钮，商品写接口返回 HTTP 403；商品运营、订单客服、售后审核和财务角色均完成本岗位正向操作及跨岗位写接口 403 验证；操作日志和登录日志均有记录，临时账号已全部删除。

## 决策记录

| 日期 | 决策 | 原因 |
|------|------|------|
| 2026-06-22 | 参考芋道架构，不直接 fork | 70% 代码不需要，保持轻量 |
| 2026-06-22 | 一级分销改为"分享奖励" | 客户需求是简单分享返利 |
| 2026-06-22 | 付费会员制（月卡/年卡） | 非免费升级体系 |
| 2026-06-22 | 不做积分、直播、拼团 | 客户明确不需要 |
| 2026-06-22 | 所有计划和文档使用中文 | 用户要求 |
| 2026-06-28 | 从开源模板迁移代码并按新架构重构 | 用户提供的开源项目作为参考基础 |
| 2026-06-28 | 先复制原生小程序快速获得 UI | 当时未考虑 uni-app 版本 |
| 2026-06-29 | 切换到 uni-app Vue2 版本 | 用户明确要求用 uni-app，原版 uni-mall 已有完整 35 页面，API 路径与 mock 后端完全匹配 |
| 2026-06-29 | 删除原生版和开源项目源码 | 代码已复制，保持项目整洁 |
| 2026-07-09 | 统一前后台 Mock 核心商品数据集 | 保证不管是前端还是后端，在 Mock 模式下都能展示完全一致的高画质真实商品图，完美呈现分类对应的商品列表 |
| 2026-07-09 | 优化二级分类首屏体验 & 补全金刚区功能 | 解决首屏冗余和点击无交互的体验缺陷，提高 Demo 呈现的高保真度和完整性 |
| 2026-07-16 | 后续阶段按“交易闭环优先”推进 | 当前项目已具备高保真 Demo，最大缺口是真实后端交易链路，先完成登录、商品、购物车、订单、支付适配，再推进会员营销和管理后台 |
| 2026-07-24 | 后端 userInfo 字段名与前端对齐 | 后端返回 nickName/avatarUrl，前端期望 nickname/avatar，统一为小写 |
| 2026-08-01 | 采用 Mock 契约优先、可替换数据源架构 | 先完整演示与验证流程，后续替换真实数据源时不重写前端、Controller 或核心交易规则 |
| 2026-08-01 | 最小管理员身份暂采用环境配置注入 | 先消除匿名管理端风险；完整管理员表、密码管理与后台账号管理在后续平台能力阶段实现 |
| 2026-08-03 | 管理后台基座搭建（Issue #1）完成 | 基于 vue-pure-admin thin 搭建 shop-admin/，完成 API 对接层、认证体系简化、路由骨架和 11 个占位页面 |
| 2026-08-03 | 管理后台登录与框架定制（Issue #2）完成 | 登录页品牌定制、顶栏/侧边栏主题配置、auth API 完善、用户信息展示、退出登录、路由守卫 |
| 2026-08-03 | 管理后台内容运营（Issue #6）完成 | Banner/频道/品牌/专题后端 CRUD + 前端管理页面全链路完成 |
| 2026-08-03 | 管理后台商品管理（Issue #3）完成 | 分类树 CRUD + 商品列表分页筛选 + 商品表单 + SKU 规格矩阵编辑 |
| 2026-08-06 | 管理后台订单管理（Issue #4）完成 | 订单列表、详情、发货、物流及支付/状态时间线全链路完成 |
| 2026-08-06 | 管理后台售后管理（Issue #5）完成 | 售后列表、详情、同意退款和拒绝原因处理全链路完成 |
| 2026-08-06 | 交易外部能力采用可配置 Provider | 开发阶段使用可复现 Mock，生产默认禁用；后续真实退款和物流实现不改管理后台 API 与核心业务入口 |
| 2026-08-12 | 退款采用数据库可靠任务与提交后执行 | 外部渠道调用不能与本地审批事务绑定，必须支持崩溃恢复、退避重试和幂等查单 |
| 2026-08-15 | 营销模块 Issue A（后端基础设施 + 交易结算接入）完成 | 4张新表、4个DO+Mapper、3个Service+定时任务、交易结算全面接入优惠券/满减/包邮、3个Controller（App端+Admin端）、89个测试全部通过 |
| 2026-08-15 | 营销模块 Issue B + C 完成 | 管理后台营销管理页面（路由+API+3个页面：优惠券/满减/包邮）、小程序优惠券中心、结算选券弹窗、满减提示条、个人中心入口 |

## 2026-07-24 Agent Loop Skill

- 新增项目内 `skills/agent-loop/`，用于以目标、行动、观察和调整的闭环推进多步骤任务。
- 该版本面向团队协作：执行前读取项目规则、计划和状态；完成后更新状态。
- 同时在 `C:\Users\Tim\.codex\skills\agent-loop\` 维护独立的个人全局版本；两份 skill 均引用 OpenAI 的 Codex Agent Loop 原文。

## 下一步行动

后续整改以 `v1.0 客户交付版.md` 为唯一任务来源：
1. 网络稳定或 CI 环境可用后补跑 `scripts/verify-dependency-audit.ps1 -RunOnlineAudit`，归档在线依赖漏洞扫描结果。
2. 使用 HBuilderX 内置编译器完成微信小程序体验版构建、上传和真机回归。
3. 最后由客户提供正式资料，完成小程序体验版/真机回归、真实微信支付退款实单、真实物流单号查询、生产部署地址和最终客户签收验收。

---

## 2026-08-23 管理后台 API 验收测试

- 对管理后台后端 API 执行全面验收测试，覆盖 7 大模块 27 个正面接口 + 14 个边界用例
- **正面测试 27/27 通过**：商品(6)、内容(4)、交易(5)、会员(2)、营销(3)、系统(5)、看板/监控(3) 全部返回 code=0
- **边界测试 14/14 通过**：未认证(401)、无效Token(401)、不存在资源(1101/1404)、分页越界/负数/超大pageSize 自动纠正、SQL注入/XSS注入安全、重复登录、错误密码
- 测试报告归档至 `docs/acceptance/v1.0-admin-api-acceptance-20260823.md`
- 发现 4 个已知问题：内容管理状态切换 Bug(中)、早期演示数据编码残留(低)、分类 update-status 方法为 PUT(低)、交易模块分页参数不统一(低)
- 修复演示数据 UTF-8 双重编码乱码：新增 `V20260823_01` 迁移脚本，修复 product_spu/category/banner/channel/brand/topic/comment/sku/member 共 9 张表的中文乱码，API 验证全部正常
- 补充修复 `content_topic.price_info` 双重编码（ID 240231/240232 的「39元起」「46元起」），CONVERT 方式对该字段部分记录无效，改用直接赋值修复，迁移脚本已同步更新
- 修复 `sys_role`（商品运营/订单客服/售后审核）和 `sys_permission`（ID 8-20 共 13 条权限）名称乱码，同样是 UTF-8 双重编码残留，迁移脚本 V20260823_01 已追加第 12/13 节
- 为支付异常和退款异常工作台添加 mock 数据：新增 `V20260823_02` 迁移脚本，插入 2 条支付异常（PENDING_TIMEOUT、AMOUNT_MISMATCH）和 2 条退款异常（REFUND_FAILED、REFUND_TIMEOUT），验收报告 T-03/T-04 术语已修正（「支付列表」→「支付异常」、「退款列表」→「退款异常」）并更新数据量
- 为日终对账工作台添加 mock 数据：新增 `V20260823_03` 迁移脚本，插入 3 条对账批次（08-20 平账、08-21 金额差异、08-22 状态差异）和 2 条差异记录，验收报告 T-05 术语已修正（「对账批次」→「日终对账」）并更新数据量
- 为用户反馈工作台添加 mock 数据：新增 `V20260823_04` 迁移脚本，插入 3 条反馈（商品相关/待处理、产品建议/处理中、客户服务/已完成），验收报告 M-02 术语已修正（「反馈列表」→「用户反馈」）并更新数据量
- 本轮验收不涉及小程序 UI、真实微信支付退款、真实物流和生产环境部署

## 2026-08-29 本地代码同步

- 已执行 `git pull --ff-only origin main`，远端返回 `Already up to date`，本地 `main` 分支已是最新代码。

## 2026-08-29 前后端剩余工作检查

- 已按 `v1.0 客户交付版.md` 复核前后端交付状态：后端测试、管理后台类型检查、管理后台生产构建、基础 CI 门禁和 `git diff --check` 均通过。
- 本轮发现并修复生产部署模板遗漏：`docker-compose.prod.yml` 与 `.env.prod.example` 已补充 `WECHAT_PAY_REFUND_NOTIFY_URL`，`verify-production-config.ps1` 已增加生产编排和环境变量模板校验，避免真实退款回调地址未注入导致生产启动失败。
- 当前代码侧主要能力已收口；剩余阻塞集中在真实客户资料、微信体验版/真机回归、真实微信支付退款、快递 100 真实物流、生产部署/回滚/备份恢复演练、依赖漏洞在线扫描和最终验收证据归档。
- 新增 `docs/delivery/v1.0-customer-info-collection-form.md`，形成可直接发客户的一次性资料收集表，覆盖微信小程序、域名证书、微信支付退款、快递 100、运营资料、协议合规和验收联系人。
- 新增 `docs/acceptance/v1.0-staging-real-channel-checklist.md`，形成内部 staging 与真实渠道验收执行总表，覆盖部署、自动化门禁、后台、小程序、真实支付退款、真实物流、生产演练和最终归档；已挂入交付手册并纳入 `verify-delivery-docs.ps1`。
- 已根据小程序后台截图补充客户资料表中已知信息：AppID 为 `wx34175bfa441e4316`，小程序名称为“陕铺Test”；AppSecret、服务器域名、微信支付权限/商户资料、上传下载域名等仍标记待提供或待配置。
- 已启动本地开发环境：Docker Desktop、`shop-mysql`、`shop-redis`、`shop-backend` 均已运行，后端商品分类接口正常；管理后台开发服务已在 `http://127.0.0.1:8848` 监听，管理员登录和资料接口验证通过；HBuilderX 微信小程序编译成功。
- 2026-08-29 再次本地启动排障确认：根因不是业务代码损坏，而是 Docker Desktop 打开后 `shop-mysql`、`shop-redis` 未自动恢复，导致 `shop-backend` 在容器内无法解析 `mysql` 主机；手动 `docker start shop-mysql shop-redis` 后，后端恢复为 `healthy`。
- 管理后台本地启动另发现 Windows 环境兼容问题：`code-inspector-plugin` 会尝试写入 `node_modules/.../record.json` 并触发 `EPERM`，已在 `shop-admin/build/plugins.ts` 中默认关闭 Windows 下的该开发插件；`corepack pnpm dev` 现可稳定启动并监听 `http://127.0.0.1:8848`。
- 2026-08-29 本地乱码排障确认：管理后台和小程序里的 `????` 不是前端渲染问题，而是 Docker 开发库中 `240xxx` 演示种子被错误导入为 ASCII 问号；`V20260823_01` 只能修复“双重编码”型乱码，无法恢复已丢失为 `?` 的原始中文。
- 已新增 `V20260829_01__reseed_corrupted_demo_utf8_rows.sql`，对 `product_category`、`product_spu`、`product_sku`、`content_banner`、`content_brand`、`content_topic`、`member_user`、`product_comment` 的 `240xxx` 演示数据进行正确中文重灌；接口复验确认后台商品列表和小程序分类页已恢复中文。
- 已修复 `scripts/migrate-db.ps1` 的 UTF-8 导入通道：将 `mysql < file` 改为 `mysql -e "source file"`，避免容器内文件重放时再次把中文写成 `?`。
- 已将管理后台与小程序前端中的货币展示统一为人民币符号 `￥`，避免浏览器或运行环境将通用 `¥` 误识别为日元；专题价格说明同时增加兼容处理，已带“元起”的文案不再重复拼接。

## 2026-08-29 商品交付标准加固

- 已将商品导入能力从单一 CSV 扩展为 `CSV/XLS/XLSX` 三种格式，并新增客户可直接填写的 Excel 模板下载。
- 新模板包含 `商品导入`、`字典`、`填写说明` 三个工作表；商品类型、分类名称、上架状态、规格名称已提供下拉选项，便于客户按固定格式录入。
- 商品导入新增三种模式：`CREATE`（新增商品）、`UPDATE`（更新已有商品）、`UPSERT`（新增并补充规格）；后台预校验和正式导入均会返回新增/更新统计结果。
- 导入分组逻辑已从“按商品名称猜测”调整为“按商品组编码明确分组”，降低多规格商品被误合并或误拆分的风险。
- 更新已有商品时，要求客户导入该商品完整 SKU 集合，避免漏传一行就把既有规格误删；新增规格或新增商品时必须填写商品组编码。
- 商品导出文件已补齐 `商品组编码`、`商品类型`、详情说明与详情图片拆分字段，支持“先导出、后修改、再导入”的客户运维闭环。
- 管理后台商品表单已进一步结构化：商品类型、分类、状态改为选择式录入；关键词改为可选可新增标签；规格名称与规格值提供预设下拉，创建商品时支持直接切换单规格/多规格。
- 商品详情编辑已改为客户可读的普通文字 + 详情图选择，不再要求客户理解 HTML；启用 SKU 管理时，SPU 价格/库存自动汇总并给出界面提示。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过；商品模块后端在 Docker Maven + Temurin 21 环境下执行 `mvn -pl shop-module-product -am test -Djava.version=21 -Dmaven.compiler.source=21 -Dmaven.compiler.target=21`，51 项测试全部通过。

## 2026-08-29 客户交付商品模板包生成

- 已新增模板生成脚本 `scripts/generate-product-template-pack.py`，可一键生成客户交付用商品 Excel 模板包。
- 已生成交付目录 `docs/delivery/product-template-pack/`，包含 5 份 Excel 模板、1 份客户填写说明和 1 份目录说明。
- 已生成客户可直接发送的压缩包 `docs/delivery/product-template-pack/陕铺-v1.0-商品Excel模板包.zip`。
- 模板包内容覆盖：空白模板、单规格新增示例、多规格新增示例、更新商品改价改库存示例、补充规格示例。
- 每份 Excel 已核验包含 `商品导入`、`字典`、`填写说明` 三个工作表；压缩包内容清单复核通过。

## 2026-08-29 商品编辑实时预览与一键恢复

- 已升级管理后台商品编辑页：由单栏表单改为“左侧编辑 + 右侧实时预览看板”布局，录入商品名称、分类、价格、图片、关键词、规格时，右侧会同步展示小程序分类页卡片、详情页首屏和规格价格预览。
- 实时预览看板新增 3 个视图：`分类页卡片`、`详情页预览`、`规格价格`，帮助客户在后台直接理解前端呈现效果，降低“改完不知道会变成什么样”的操作焦虑。
- 商品编辑页新增“恢复到上次保存”按钮；当前编辑内容如果尚未保存，可一键回退到本次进入页面时的已保存状态。新建商品页则可一键恢复为空白表单。
- 页面头部与预览看板均增加“未保存修改”状态提示，便于操作员判断当前预览是否仍处于草稿态。
- 该恢复能力当前覆盖“本次商品编辑会话”的回退，不是全站级历史版本回滚；如需保存后多版本恢复，后续可基于操作审计或商品快照继续增强。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过。

## 2026-08-29 全站预览中心落地

- 已新增管理后台路由“全站预览中心”，用于集中预览小程序首页内容位、商品详情和内容卡片，不再要求操作员在后台和小程序页面之间来回猜测对应关系。
- 商品编辑页、Banner、频道、品牌、专题页面均已接入预览中心草稿同步；在另一标签页打开预览中心后，编辑中的未保存内容会自动同步到预览看板。
- 商品保存、商品导入、批量上下架、批量改价/改库存/改分类/改排序，以及内容位的新增、编辑、删除、状态切换、专题关联商品保存后，预览中心会自动刷新正式数据，不需要人工反复点刷新。
- 预览中心已增加正式数据手动刷新按钮、草稿同步状态侧栏和单场景清空草稿操作，便于运营在演示、上架和排查时确认当前看到的是“草稿态”还是“正式态”。
- 商品预览对轮播图 JSON 解析增加了容错处理，避免历史脏数据导致预览页报错。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过。

## 2026-08-30 全站预览中心一键回退

- 已新增数据库迁移 `V20260829_02__admin_operation_snapshot.sql`，落地 `admin_operation_snapshot` 可回退快照表，保存商品和内容操作的前后状态、对象 ID、操作人和回退状态。
- 商品侧已覆盖保存商品、导入商品、单条新增/更新/删除、批量上下架、批量改分类、批量改排序、批量调价、批量调库存的可回退快照记录。
- 内容侧已覆盖 Banner、频道、品牌、专题的新增/更新/删除/状态切换，以及“专题关联商品”保存的可回退快照记录。
- 已新增 `AdminOperationSnapshotService`，支持商品与内容最近操作列表查询、快照恢复和“只允许从最近一次相关操作开始回退”的安全校验，避免跨版本乱序回退把数据覆盖坏。
- 商品恢复逻辑现支持按快照重建 SPU/SKU，并在需要时删除“仅存在于回退前后差异中的新增商品”；内容恢复逻辑支持按原 ID 恢复 Banner、频道、品牌、专题和专题关联商品。
- 管理后台“全站预览中心”右侧已新增“商品一键回退 / 内容一键回退”面板，运营可直接看到最近操作、对象名称、时间，并一键恢复到修改前状态；回退后预览中心会自动刷新正式数据并清理对应草稿。
- 本轮测试中发现商品导入预览返回的 `affectedSpuIds` 被错误赋值为不可变列表，已修复为可追加列表，避免正式导入阶段追加受影响商品 ID 时抛出 `UnsupportedOperationException`。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过；后端商品模块在本机 Java 版本受限情况下使用 `mvn --% -pl shop-module-product -am -DskipTests package -Djava.version=21 -Dmaven.compiler.source=21 -Dmaven.compiler.target=21 -Dmaven.compiler.release=21` 编译通过，随后 `mvn --% -pl shop-module-product -am test -Djava.version=21 -Dmaven.compiler.source=21 -Dmaven.compiler.target=21 -Dmaven.compiler.release=21` 共 51 项测试全部通过。

## 2026-08-30 全站预览中心可点击编辑

- 已将“全站预览中心”升级为轻量可视化运营台：左侧预览页中的 Banner、频道、品牌、专题和商品卡片/商品详情首屏均可直接点击选中，右侧自动打开对应编辑面板。
- 本次改造没有推翻原后台页面；商品、内容、权限、导入导出、回退逻辑均继续复用现有接口和数据结构，仅在预览中心额外叠加“点哪里改哪里”的可视化编辑壳层。
- 右侧编辑面板已接入结构化表单控件：图片改为素材选择器，跳转改为链接选择器，分类/类型/状态改为下拉或分段选择，商品关键词支持多选与自定义补充。
- 商品可视化编辑支持常用展示字段修改，以及单规格商品的价格/库存修改、多规格商品的常用 SKU 图片/价格/库存修改；复杂的新增规格维度与重建 SKU 矩阵仍保留“打开原后台页”入口，避免把轻量运营台做成复杂表单翻版。
- 左侧预览在编辑时会继续走现有草稿同步机制，因此运营在预览中心里修改字段时，首页卡片、内容位卡片和商品详情首屏会实时回显，不需要反复刷新页面验证效果。
- 当前预览中心已同时具备三层保护：实时草稿预览、最近操作一键回退、打开原后台深度编辑入口，适合客户日常维护时先用“可视化改常用项”，复杂场景再进入原页面。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 再次通过。

## 2026-08-30 可视化装修小白操作体验

- 已将原“全站预览中心”提升为左侧一级菜单“可视化装修”，默认入口为“实时预览与编辑”；原地址仍会自动跳转，商品和内容页中的入口文案也已同步为“打开可视化装修”。
- 可视化装修首屏新增三步操作引导：先点左侧内容、再按右侧提示填写、最后确认保存；编辑面板会明确显示“正式数据”或“未保存草稿”状态。
- 录入规则已在控件旁直接说明：图片从素材库选择、跳转使用选择器、分类与状态使用结构化控件；人民币金额、库存、排序和库存调整原因均有范围与格式限制。
- 保存前新增统一校验：阻止缺少名称、主图/内容图、商品分类、无效价格/库存、市场价低于售价和无库存调整原因的提交；品牌名称重复仍由后端作为最终规则校验。
- 切换编辑对象、关闭编辑或离开页面时，如存在未保存修改会先要求确认；“放弃本次修改”会恢复当前正式数据，已保存的最近操作仍可在右侧一键回退。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 和 `git diff --check` 均通过。

## 2026-08-30 可视化装修运行环境与跳转规则修复

- 已定位“接口不存在”的运行根因：本地 `shop-backend` 容器仍运行旧镜像，未包含操作快照接口；已重新构建并无依赖重建后端容器，商品和内容回退接口均已验证返回 `401` 未登录而非 `404`，说明路由已正常加载。
- 已补执行 `V20260829_02__admin_operation_snapshot.sql`，创建并登记 `admin_operation_snapshot` 表；全量迁移脚本因远端改动过的历史乱码修复迁移校验和不一致而按保护规则停止，本次未改写历史迁移。
- 已修复 Banner/频道跳转规则与界面“不跳转”选项不一致的问题：空跳转现在是合法值，且不会参与跳转地址重复校验；非空跳转仍要求小程序 `/pages/` 路径或 HTTPS 地址。
- 验证通过：后端 Docker 镜像 Maven 构建成功，`/actuator/health` 返回 `UP`，两个回退接口均可命中。

## 2026-08-30 管理后台列表横向查看

- 已盘点并覆盖管理后台 42 张 `el-table`，包括商品、订单、库存、内容、售后、支付、退款、营销、系统和各类详情弹窗中的明细表。
- 所有列表统一启用常显横向滚动条；当列数较多或浏览器窗口变窄时，可拖动底部滚动条查看右侧完整字段和操作列，不再强行压缩排版。
- 已统一横向滚动条高度、颜色和最小拖动手柄尺寸，保证它在浅色后台中容易被发现和操作；现有固定列、权限和业务逻辑不受影响。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过。

## 2026-08-30 可视化装修入口数据一致性

- 已修复不同入口进入可视化装修时数据不一致的问题：编辑面板加载现有内容不再自动生成草稿，避免仅查看就把旧值覆盖到预览中。
- 商品列表以及 Banner、频道、品牌、专题列表打开可视化装修时，统一使用正式数据刷新模式，进入时会清理旧草稿并重新读取后端正式数据。
- 商品或内容编辑页主动打开预览时，仍保留实时草稿能力，确保用户正在填写的内容可以即时查看前端效果。
- 本地预览草稿新增 15 分钟自动过期机制，旧会话不会长期干扰后续预览。
- 页面右上角“刷新正式数据”现会清理草稿并重新读取后端数据，便于操作员随时回到唯一可信的正式版本。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过。

## 2026-08-30 可视化装修小白保存校验

- 已拆分内容重复提示：频道名称、频道跳转目标、Banner 跳转目标、品牌名称和专题标题都会说明具体冲突字段及已占用对象，不再使用“名称或地址不能重复”这类模糊报错。
- 可视化装修会在发送保存请求前，按当前正式数据检查频道、Banner、品牌和专题的重复项；客户可在右侧直接知道该改名称还是改跳转目标。
- 品牌图片、专题图片调整为可选字段；下架商品允许暂不补主图，重新上架时仍会检查主图、售价、规格和库存等必要数据。
- 后端继续执行同一套最终校验，防止多人同时编辑或绕过界面时写入重复数据；空跳转保持合法且不参与重复判断。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过；后端 Docker 镜像 Maven 构建成功，重建 `shop-backend` 后健康检查返回 `UP`；`git diff --check` 通过。

## 2026-08-30 历史跳转数据兼容

- 已修复“只改频道名称却被旧跳转地址拦截”的问题：保存时只检查本次变更的名称或跳转目标；未修改的历史跳转数据不再阻止普通改名。
- 运营人员主动把跳转目标改为已被占用的目标时，前端和后端仍会说明冲突频道或 Banner，避免产生新的重复跳转。
- 验证通过：管理后台 `corepack pnpm typecheck` 通过；后端 Docker 镜像 Maven 构建成功，重建后健康检查返回 `UP`。

## 2026-08-30 管理后台列表横向拖动体验

- 已固定所有 Element Plus 表格的外框宽度与内部滚动容器行为，横向拖动只移动列内容，不会改变列表所在页面的总宽度。
- 横向滚动条改为始终可见的 16px 轨道和至少 56px 的手柄；默认、悬停和按住时分别提供清晰的颜色、边框和阴影反馈，拖动热区更宽且不再透明。
- 继续使用组件原生实时滚动，拖动手柄时表格内容会同步移动，可直接看到松手后的展示位置。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过。
- 已进一步以高优先级强制覆盖 Element Plus 横向滚动条的默认透明样式：轨道、手柄、悬停和按住状态均不可透明，拖动热区和指针状态保持稳定。
- 已完全重启管理后台开发服务，当前 `http://localhost:8848` 由新进程监听，排除了 Vite 热更新或浏览器旧样式缓存的影响。

## 2026-08-30 小程序下单可执行引导

- 已修复结算页无地址状态：无论接口返回空对象还是空地址，页面都会稳定显示“请先添加收货地址”的可点击卡片。
- 首次进入无地址结算页，以及无地址点击“提交订单”时，均会弹出“下单前需要添加收货地址”的确认引导；点击“去添加”会直接进入新增收货地址页，而不是只显示无法执行的 toast。
- 购物车结算和商品立即购买共用该结算页，因此两条下单路径均已覆盖；新增地址保存后返回结算页会重新读取并选中地址。
- 验证通过：`git diff --check` 通过；已确认 HBuilderX 和微信开发者工具均在运行。小程序仍应以 HBuilderX 内置编译器重新编译，避免 Node.js 24 与 uni-app Vue2 CLI 的已知兼容问题。

## 2026-08-30 小程序提示可执行性盘点

- 已盘点小程序页面和组件中约 60 处 toast、modal 与提示调用，并形成 `docs/acceptance/2026-08-30-miniapp-actionable-guidance-audit.md`。
- 已确认真正需要跨页面引导的高优先级场景是“下单缺收货地址”，本轮已完成；未登录、支付未完成、删除确认、订单操作和售后操作已有可执行入口。
- 商品失效清理、下单失败按后端原因分流、规格未选时自动突出选择区、无物流时按订单状态说明，列为下一批体验增强项；表单格式错误仍应在当前页定位，不宜强制跳转。

## 2026-08-30 小程序提示引导闭环

- 购物车失效商品现提供“一键清理失效商品”；勾选、全选、加数量和结算时都会给出明确处理入口，且全选状态只计算可结算商品。
- 下单失败会保留后端具体原因并按类型引导：缺地址去新增地址，商品/库存变动返回商品或购物车，优惠券失效重新选择，其余情况可刷新订单信息后重试。
- 商品规格未选完整时会自动打开规格选择区并高亮未选的规格组；订单列表和订单详情中的无物流提示改为备货中、物流同步中等可理解状态。
- 验证通过：`git diff --check` 通过；HBuilderX 内置编译器已自动更新购物车、商品、结算、订单和订单详情的 `mp-weixin` 构建产物，关键引导文案可在编译后的 JS 中检索到；仍建议在微信开发者工具中完成交互复验。

## 2026-08-30 可视化装修小白体验审查

- 已以首次使用管理后台的客户视角审查“可视化装修 / 实时预览与编辑”，结论归档至 `docs/acceptance/2026-08-30-visual-editor-novice-ux-audit.md`。
- 当前已有点击编辑、草稿预览、结构化控件、保存校验和一键回退；下一轮应优先补齐固定修改摘要、保存前可视化体检、可编辑地图与完整内容入口。
- 该审查只形成体验改进清单，未改变现有管理后台功能或接口。

## 2026-08-30 可视化装修小白增强

- 可视化装修新增固定草稿操作条：会清楚列出已修改字段，并提供“放弃本次修改”和“检查并发布”，避免小白忘记当前是否仍在草稿状态。
- 发布前改为先展示变更摘要和体检结果：必填、价格、库存、重复内容等问题会阻止发布；图片比例、上架零库存、跳转目标等会以可理解的提醒呈现。
- 首页预览各区块均可“查看全部”，可从完整的 Banner、频道、品牌、专题、商品列表中选择任一项回到预览编辑；不再把预览中的前几条误认为全部数据。
- Banner、频道的跳转目标会显示为商品名、专题名或固定页面名，并可在预览中测试商品、专题和首页跳转。
- 默认隐藏排序权重等低频字段，运营人员需点“更多设置”才会展开；保存成功后会明确提示可通过既有一键回退恢复最近操作。
- 验证通过：管理后台 `corepack pnpm typecheck`、`corepack pnpm build` 均通过。

## 2026-08-30 内容素材校验兼容

- 已修复 Banner、频道、品牌、专题在可视化装修中更换素材后被“必须使用 HTTPS 或小程序静态资源路径”误拦截的问题。
- 根因是内容管理仍使用旧的地址前缀校验，而素材库本地开发环境会返回 `http://127.0.0.1:8085/uploads/material/...`；内容管理现与商品管理统一复用素材库校验，素材库图片、配置白名单和既有 HTTPS 图片均可正常保存。
- `file://`、临时文件地址和非素材库 HTTP 地址仍会被拒绝，避免不安全或失效图片进入正式数据。
- 验证通过：商品模块 Maven 构建通过；Docker 后端镜像已重建并替换运行容器，`/actuator/health` 返回 `UP`。

---

## 2026-08-29 小程序客户汇报前验收测试

- 创建小程序全功能客户汇报前验收测试清单，覆盖 20 个功能模块共 96 个测试用例
- 测试文档归档至 `docs/acceptance/v1.0-miniapp-demo-acceptance.md`
- 已实现功能模块：首页(9)、搜索(7)、分类(3)、商品详情(12)、购物车(8)、登录授权(4)、个人中心(5)、订单(7)、地址(4)、收藏(3)、足迹(2)、优惠券(5)、评论(3)、反馈(2)、设置(3)、法律文档(3)、专题(2)、品牌(2)、结算(5)、新品/热销(2)、导航(2)、UI一致性(3)
- 待客户资料功能：真实微信支付、真实物流查询、真机兼容性、微信分享、提审上线
- 测试状态：⏳ 待执行，截图待采集

---

## 2026-10-31 本地启动排障：管理后台提示“系统异常”

- 根因一：Docker Desktop 未启动，MySQL（3307）、Redis（6380）、后端（8085）均未运行，管理后台的 `/admin-api` 代理请求失败
- 根因二：`code-inspector-plugin` 的 dev-server 中间件会抢占 `/admin-api/*` 请求，导致页面能打开但接口永久挂起；已在 `shop-admin/build/plugins.ts` 改为默认关闭，需要源码跳转时设置 `VITE_CODE_INSPECTOR=true`
- 微信开发者工具启动失败与后端无关：需在工具「设置 → 安全设置」开启服务端口，HBuilderX 才能通过 CLI 调起；也可手动导入 `shop-miniapp/unpackage/dist/dev/mp-weixin`

## 2026-10-31 品牌更名：药食同源 → 陕铺

- 小程序名正式确定为「陕铺」，全仓品牌文案统一替换：小程序页面/分享文案/导航栏标题/manifest、管理后台登录页与平台标题、后端 POM 描述、SQL 种子与迁移、脚本与交付文档
- 商品模板包重命名为 `docs/delivery/product-template-pack/陕铺-v1.0-商品Excel模板包.zip`，生成脚本输出文件名同步调整
- 本地演示库 `content_topic` 中已有专题标题同步更新；`shop-miniapp/unpackage/dist`、`shop-admin/dist` 为构建产物，重新构建后自动生效
- 更名后已完成一次全量重构建与启动：后端 `mvn clean install -DskipTests` 后以 `shop-server-1.0.0-SNAPSHOT.jar` 启动（8085，profile dev）；管理后台 `pnpm dev` 重启（8848）；小程序用 `HBuilderX cli launch mp-weixin --compile true` 重新编译成功，产物已为「陕铺商城」。微信开发者工具的服务端口仍未开启，`launch mp-weixin` 直接调起模拟器依旧失败

---

## 2026-11-03 进度对齐与商品录入交付评估

- 基于远端 main `92d83bddcc`、Liming 聊天截图、当前代码和交付资料完成只读审阅，新增 `docs/delivery/2026-11-03-progress-alignment.md`。
- 确认 10 月 31 日代码展示名已改；商品管理、素材上传、Excel 导入、预览与模板包已有实现。微信平台名称、备案与真实部署状态尚未验证。
- 建议优先交付受控的商品录入后台。现有 prod/staging 启动校验强依赖微信支付、退款、物流和小程序凭据，需要先按规格/计划落实仅后台录入部署模式，或资料齐备后使用完整生产部署。
- 识别近期改名修改历史迁移的升级风险；旧库需备份并在副本核对，不能跳过校验或覆盖迁移记录。
- 本轮实际通过生产配置、交付文档和管理后台生产就绪三项静态检查；未部署、未执行真实支付退款、未完成客户签收，不将静态通过视为生产验收。

## 2026-11-03 客户完整交付收口方案

- 新增规格 `specs/2026-11-03-customer-release-closure.md` 与执行计划 `plans/2026-11-03-customer-release-closure.md`，作为原 v1.0 计划的交付执行补充。
- 明确同一生产数据分 M1 商品录入后台、M2 完整商城两个里程碑；列出 D01–D16 具体改动、W01–W12 工作包、资料依赖、验收矩阵、发布顺序、备份恢复和资产交接。
- 继续静态核对发现退款/手机号登录匿名白名单遗漏、小程序 API 文档重复路径、备份/环境变量文档不一致、CI 外部命令退出码传播、商品回退历史库存等需修复或运行复验的问题。
- 本轮仅交付方案与规格，未实施业务修复或部署；排期为资料及时到齐和人员可用前提下的初始估算，不将平台审核等待算作可控工期。

## 2026-11-04 交付整改实施中

- 当前分支 `codex/customer-delivery-closure`，按完整交付收口计划执行，尚未达到最终交付状态。
- 已接入 catalog/commerce 模式、应用层入口拦截与交易任务隔离；修正退款/手机号登录白名单，录入模式保持后台身份及权限检查。
- 已增加店铺展示配置表、后台设置与小程序读取；商品默认下架；历史回退不再覆盖库存/销量/价格，并新增回归测试。
- 已将改名涉及的 4 个历史迁移恢复为改名前版本，品牌变更使用新增迁移。已有不同校验历史的库仍需副本核对，未声称升级已验收。
- 已固定 pnpm、Node 容器及 Maven 插件；补检查脚本外部退出码处理、业务就绪地址及固定容器 UID。
- 本轮已通过：后台 TypeScript 检查、生产构建、小程序地址 5 项用例、diff 格式检查。后端完整打包与 verify 已通过（本机 Java 24 验证，生产 Java 25 容器仍待验证）。
- 未完成项：完整迁移清单/生产清洁初始化、部署发布与数据库素材备份恢复工具、端到端业务和真实渠道验证、客户截图教程及最终审查。Docker 引擎当前不可连接，不能将容器部署标为通过。

## 2026-11-04 后端构建验证结果

- Maven verify 成功，11 个模块通过；Surefire 汇总 152 项测试，失败 0，错误 0，跳过 0。
- 验证采用本机 Java 24 与显式编译参数，不能替代 Java 25 生产镜像验证。
- 仍未完成全量交付及最终审查；部署、迁移、备份恢复及端到端验证继续执行。

## 2026-11-04 发布预检与成套备份工具

- 新增 `release_preflight.py`，校验交付模式、真实环境值、弱密码、CORS、渠道依赖及 AppID；4 项单元测试通过，示例占位环境按预期被拒绝。
- 新增 `delivery_backup.py`，数据库与素材成套归档、SHA256 校验、维护窗口恢复后端、仅允许新隔离库恢复；5 项离线测试通过。当前是未加密归档，不将其视为已完成加密异机灾备。
- 操作说明见 `docs/deployment/delivery-backup-tools.md`；真实 MySQL 导出恢复尚未验证。Docker Desktop CLI 启动仍未使引擎可连接，未执行任何生产库操作。
- 继续待办：正式清洁初始化与完整迁移门禁、真实部署/恢复演练、自动加密异机备份与通知、端到端/真机渠道验收和最终审查。本记录不代表交付完成。

## 2026-11-04 交付候选版收口与复核

- 实现正式空库初始化、全量迁移版本/校验和门禁、历史校验先行、演示业务数据清理、独立管理员密码与统一发布入口；实际数据库执行尚待环境验证。
- 增加随机配置生成、AES-GCM 加密异机备份、独立备份新鲜度检查、systemd 模板、隔离恢复保护、发布手册与客户日常指南。
- 补齐收货后评价入口并绑定所选订单；店铺 Logo 使用素材选择及引用保护；录入模式登录进入商品列表并过滤不适用菜单。
- 支付验签支持微信公钥及多证书轮换配置，新增真实 RSA 签名正反用例；真实渠道尚待客户资料。
- 本地验证：后端 160 项测试及 11 模块构建通过；Python 3.12/cryptography 50.0.2 的 19 项工具测试通过；后台类型检查和构建通过；小程序开发编译成功。发行因 HBuilderX 未登录被拒绝，未误标通过。
- 前端生产依赖报告清零；后端完成补丁升级与在线扫描，保留两组当前应用未发现受影响功能入口的组件报告，详见依赖安全审查。
- 已定位远端 main CI 原有失败为 Node 缓存初始化时找不到 pnpm，候选版工作流已调整安装顺序并加入工具测试和报告归档。
- 完成状态与人工资料清单见 `docs/delivery/2026-11-04-人工事项与交付状态.md`。真实部署、数据库/恢复、真机和资金验收未完成，不标记最终交付完成。

## 2026-11-04 远端验收推进

- 已推送候选分支并建立草稿 PR #61，不合并、不宣称生产交付。Java 25、后台构建和真实 MySQL 迁移门禁正在 GitHub 运行。
- 新增 `verify_catalog_runtime.py` 与独立 CI 工作：在全新临时 Linux 运行器执行正式部署脚本、HTTPS、真实 HTTP 登录/权限/录入、数据库与素材加密备份及隔离恢复、就绪探测故障注入。
- 脚本拒绝已有数据目录，仅允许临时 GitHub 运行器；测试报告不含密钥或数据库归档。新增容器演练尚待 CI 执行结果，未预先记为通过。
- 第一轮远端门禁 `41754876853` 已全部通过，包括正式 Java 25 后端验证、后台生产构建与真实 MySQL 迁移；新增容器演练运行 `41755325224` 失败，继续定位，不计为验收通过。
- 加入隔离 Mock 交易 HTTP 闭环及数据库一致性演练；CI Maven 使用独立中央仓库配置并对齐实际缓存目录，已本地验证显式 settings 生效。
- 已定位首轮容器演练失败为测试错误期待 HTTP 400；素材引用保护实际返回约定的 409。修正为同时核对 HTTP 409 与业务码 409，并继续验证后续录入和恢复步骤；之前部署、上传、登录、配置步骤已在该次运行通过。
- 新增交易流程已跑通；一致性检查发现历史演示种子的 6 个销量记录不匹配订单。本轮隔离交易库改为保留系统权限、清除演示业务数据后验收，不修改生产数据、不降低一致性断言。
- 容器演练加入固定 Playwright 的真实浏览器登录、商品列表、新增默认下架、店铺设置保存刷新和截图；截图明确标为临时演练，不能代替客户生产截图。
- 发布改为构建一次封存镜像包，部署必须 `--bundle`，校验源码 commit、归档 SHA256 和各服务镜像 ID；测试与客户主机使用同一产物，新增篡改/错误版本/可变标签拒绝测试，容器链路继续由 CI 实测。

## 2026-11-14 远端更新与交付分支对比

- 已获取全部远端分支：main 仍为 `92d83bd`；11 月 10 日新更新位于 `feat/shanpu-admin-guide` 的 `f81b0d1`，未合并 main，未查到该分支 PR。
- 新分支补齐 18 节/17 图教程、离线 HTML、打包与名称配置；我们的 `bf549ea` 本地与远端相同。建议技术实现以我们的分支为基础，吸收新教程并校准差异。
- 复核最新 CI `41761959856`：delivery-gate（含 Java 25、MySQL、Mock 交易及一致性）已通过；catalog-runtime 在浏览器登录后等待商品路由超时，尚未执行后续完整备份恢复，不标记通过。
- 模拟合并仅发现状态文档和首页分享标题两处内容冲突；没有合并业务代码。详细对比、教程校准项与优先级见 `../delivery/2026-11-14-远端更新与交付分支对比.md`。

## 2026-11-14 后续完整交付方案

- 新增补充规格 `specs/2026-11-14-final-customer-delivery.md` 和执行计划 `plans/2026-11-14-final-customer-delivery.md`，作为接下来的任务来源，继承 11 月 3 日方案。
- 按 M0 技术候选、M1 正式录入、M2 真实商城分阶段；T01–T18 明确代码教程整合、失败修复、数据/权限/安全、镜像产物保留、恢复回滚、实际部署、渠道真机、培训签收和人工资料依赖。
- 补入现有验收表旧迁移口径、政策配置规格差距、虚拟履约限制、备份周期/过期判断与 RPO 目标不匹配、独立故障域核实和升级维护窗口等待处理项。
- 本轮为方案文档，未合并业务代码、修复运行失败或执行部署。下一执行入口为 T02 浏览器失败诊断；任何阶段按本次运行证据放行，不提前勾完成。

## 2026-11-14 客户准备资料离线核对

- 已读取两个客户 ZIP 及嵌套 Word/证书：含面板 Word 在两包中相同；存在服务器 IP 解析记录、面板账号密码、域名 TLS、商户号、商户证书/私钥、支付公钥与 API v3 密钥候选值。
- 离线确认域名证书与私钥、商户证书与私钥配对；商户号与证书身份一致；API v3 候选长度 32 字节。域名叶证书按当前日期有效，2027-02-10 到期，仅覆盖根域名与 www。
- 未发现完整宝塔入口、明确 SSH 资料、小程序 Secret、支付公钥 ID、物流账号和独立备份资料。备案只有文档声明，TLS 证书不作为备案通过证明。
- T11/T14 更新为部分资料已收到、仍待访问核验及补缺。详细脱敏报告见 `../delivery/2026-11-14-客户准备资料核对.md`；未连接客户系统，未解压或提交原始密钥，未执行文档里的操作指令。

## 2026-11-14 夜间继续实施

- 按 T02 找到登录阻塞：初始化工具生成 32 字符密码，登录表单却限制为 8–18 字符，因此 API 登录成功而浏览器无法发出登录请求。已改为登录必填校验，密码真实性仍由后端核验；新建/修改密码策略未放宽。
- 浏览器验收增加登录 HTTP 状态/业务码及表单错误诊断，失败截图遮盖密码；不保存 Token、请求体或浏览器会话。修改后待实际 CI 复验。
- 今晚先完成不依赖客户账号的整改、整合与隔离验证，不登录或修改客户服务器，不要求客户在夜间补资料。

## 2026-11-10 GitHub同步、陕铺名称与后台教程


- 经用户明确授权，已完整快进同步 GitHub `main`：`3d52bd1` → `92d83bd`，包含远端已提交增删；核对本地 `main` 与 `origin/main` 提交差异为 `0 0`。
- 本次在 `feat/shanpu-admin-guide` 工作分支统一小程序应用名称、H5标题、默认导航标题、开发工具项目名与首页分享品牌为“陕铺”，AppID保持原值；客户资料表名称示例同步更新。
- 新增客户图文教程：`docs/delivery/shanpu-admin-guide/操作教程.md`，共18个章节、17张编号截图；提供离线HTML阅读版、生成脚本和维护说明，并在仓库首页与交付手册加入入口。
- 教程覆盖微信官方名称与应用内品牌的区别、商品名称/分类/简介、图片与详情、SKU价格、库存增减、上下架、新增商品、装修草稿与发布、回退、常见问题和客户权限说明。
- 截图使用当前前端源码和隔离演示接口，不连接真实业务数据库；正式小程序名称仍需账号管理员在微信公众平台核验或修改，源码改名需重新编译发布生效。
- 验证通过：配置解析与名称/AppID断言；HTML离线加载18章节与17图片、全部本地链接和目录锚点、原图打开、390像素手机阅读布局；`git diff --check`通过。
- 未创建正式客户账号、未变更正式权限、未上传发布小程序。
- 按用户补充要求，使用公开版 humanizer 技能通读并润色教程全部18个章节，正文改为直接说明操作与字段含义；相关3张截图、离线HTML及完整压缩包同步更新。已核对图片和链接引用、行内示例值保持一致，离线阅读检查及压缩包21个文件内容一致性检查通过。
- 用户已要求提交并推送 GitHub，本次同步分支为 `feat/shanpu-admin-guide`，交付内容包括名称配置、完整图文教程、截图和压缩包。

## 2026-11-13 陕铺后台教程逐节复核

- 核对18节操作，21项相关后端测试通过。演示浏览器复现了默认商品运营角色登录跳转403、仅有商品权限时装修预览加载失败、无 SKU 的旧商品无法保存名称三处问题。
- 用隔离演示接口复测上传、商品保存和新增、上下架、库存调整、装修发布和内容回退的提交动作。详细结果见[逐节操作复核](plans/2026-11-10-shanpu-admin-guide.md#2026-11-13-逐节操作复核)。
- 已补充教程中的权限条件、库存限制及回退范围。Docker 引擎未能启动隔离数据库，真实后端、微信端和客户账号仍待联调。
- 按用户要求扩展到正式账号、实际写入回读、微信公众平台名称和小程序端全流程验收。已定位微信公众平台入口，仓库交付资料中的正式后台网址仍待提供。实际结果待登录、可写验收数据及同环境小程序入口到位后填写。
- 修复受限角色登录及返回工作台、装修入口权限、旧商品默认规格、长密码登录和库存流水查询。在独立 MySQL、Redis 和 Spring 后端实测账号、商品写入回读、库存、上下架、Banner 发布回退及小程序商品和首页接口。后端150项测试通过，前端类型、权限矩阵和阅读版检查通过。正式环境账号、微信公众平台名称和微信客户端展示待实测。

## 2026-11-17 陕铺首轮验收准备

- 整理[首轮主流程验收](plans/2026-11-10-shanpu-admin-guide.md#2026-11-17-首轮主流程验收)：从商品运营登录开始，走商品保存回读、库存流水与上架、装修发布、同环境小程序读回、回退和下架；交易另用测试单验收。
- 核对上次五项修复均在当前本地工作区，尚未纳入分支提交。本轮复跑后端150项测试、后台类型检查及权限矩阵，均通过。正式后台与微信端仍需在部署对应版本后联合验收，微信公众平台官方名称待管理员核对。
- 本地验收服务已启动：隔离 MySQL 和 Redis 使用全新数据卷，已应用全部迁移，旧容器未启动。后台 `http://127.0.0.1:8848/` 返回 200，后端 `http://127.0.0.1:8085/actuator/health` 返回 UP，小程序商品列表接口正常。已创建本机商品运营测试账号并通过登录接口验证角色与商品列表权限。
- 第 1 步商品运营登录通过。第 2 步用户确认 SKU 滚动条正常且商品保存成功。第 3 步以商品运营角色实测「测试商品」5 包（SKU 240051），库存 30 → 34 → 32，两笔流水及调整原因均核对通过，商品列表显示已上架。结果与截图已写入 [人工验收 Word 文档](../acceptance/人工验收.docx)。
- 修复商品编辑页 SKU 表格滚动条误显示、遮挡末行按钮及拖动回跳。浏览器复验全列可见时隐藏滚动条，窄屏可拖动、可完整查看图片操作按钮，后台类型检查通过。
- 排查后台横向滚动，共 25 个页面、42 张表格。已统一改用原生滚动，移除共用的强制显示样式。宽屏和窄屏检查了 25 个页面及 8 个子界面，商品列表末行操作可见，拖动时表头和表体同步。静态覆盖检查、后台类型检查和生产构建通过。
- 第 4 步后台接口验收通过。商品运营账号更新本地演示 Banner 240201，重新读取的后台和首页接口均返回新图与「测试商品」240005 的链接，图片返回 HTTP 200，操作记录编号为 3。结果及用户提供的装修截图已保存到人工验收文档。微信小程序实机验收按用户要求暂缓。
- 第 6 步 Banner 回退后台接口验收通过。已回退本地发布记录 3，后台和首页接口均读回 Banner 240201 的原图和指向商品 240001 的原链接，结果已保存到人工验收文档。验收商品下架待验证。

## 2026-11-18 全部修改审查与 GitHub 同步

- 按用户要求检查当前工作区全部 53 个变更文件，包含后台权限与登录、旧商品默认规格及库存、表格原生滚动、教程阅读版与压缩包、人工验收 Word 文档。独立代码审查未发现阻塞提交的确证缺陷。
- 本轮验证：后端 Maven 150 项测试全部通过（失败、错误、跳过均为 0）；后台 TypeScript/Vue 类型检查、生产构建、管理员权限矩阵和 `git diff --check` 通过。教程 18 章节、17 张图片、压缩包全部 21 个文件一致性及 Word 文件完整性检查通过。
- 全部修改在现有 `feat/shanpu-admin-guide` 分支统一提交并同步 GitHub；本轮未执行正式环境、真实数据库并发或微信客户端交互验收，已有待验收项继续保留。

## 2026-11-18 恢复人工验收后台

- 按用户要求启动 Docker Desktop，沿用已有的 `shanpu-acceptance-mysql`、`shanpu-acceptance-redis` 容器及原验收数据，二者健康检查正常。
- 已启动本地 Java 后端和管理后台开发服务，素材目录沿用 11 月 17 日验收上传目录。后台 `http://127.0.0.1:8848/` 返回 HTTP 200，后端健康检查为 UP，商品分类接口返回成功及 15 项数据，后台接口代理返回预期的未登录 HTTP 401。
- 本轮只恢复服务，未执行商品下架等业务验收。下一步仍为测试商品 240005 下架；原第 5 步微信端核对继续暂缓。详细操作在聊天中说明，Word 只登记实际结果及截图。

## 2026-11-18 分类及同类初始化乱码修复

- 用户确认完成第 7 步并在 WPS 添加截图；截图中测试商品 240005 为下架、库存 32。第 8 步新增单规格商品尚在执行，第 5 步微信端核对继续暂缓。后续验收文字在聊天中提供，由用户自行加入文档及截图。
- 新增商品分类下拉框的三条乱码来自初始化分类 6、7、8 的存量文本，数据库与分类接口均可复现，前端按接口名称直接展示。
- 按用户要求扩大到 41 张表、682 条记录的主要中文展示字段，检查了 336 个非空字段；共发现 13 个可还原的双重编码字段，分布在分类、Banner、品牌、专题、默认运费规则和管理员昵称。相应正常文本在源码种子中有据可查。
- 新增 `V20261118_01__repair_legacy_seed_text_encoding.sql`，仅按记录编号与旧值字节精确修复，不覆盖正常或自定义文本；初始化 SQL 显式声明 utf8mb4。新增测试夹具并扩展迁移回归，验证 13 字段恢复、分类关联保留、自定义名称保护及重复执行。
- 验证：修复前回归准确复现分类乱码失败；修复后独立测试库全量迁移及重复执行通过。当前验收库增量迁移成功，复扫同类乱码字段为 0；分类接口读回正确中文，商品、SKU、订单、售后表修复前后校验值一致，测试商品仍下架且库存 32。`git diff --check` 通过。该排查为已覆盖字段中的同类编码问题检查，不代表所有业务功能均已验收。

## 2026-11-18 商品导出与部署图片访问核对

- 用户确认第 10 步可正常导出。当前两个新增验收商品的主图均保存为 `http://127.0.0.1:8085/uploads/material/...`；CSV 导出直接保留数据库图片链接，不内嵌图片。
- 已核对生产配置支持通过 `MATERIAL_PUBLIC_BASE_URL` 生成公网 HTTPS 素材地址，并挂载素材目录。部署时需迁移现有图片、更新存量本机链接并重新导出；旧 CSV 中的本机地址不会自动变化。跨电脑图片访问待真实服务器环境验证。

## 2026-11-14 教程分支整合

- 已整合教程分支 f81b0d1，保留双方状态记录和动态店名；配置名称统一为陕铺，分享标题去除重复拼接的商城。教程内容及旧演示截图仍须按候选版校准。

## 2026-11-14 登录复验与备份目录修复

- CI `43469564030` 的 Java 25、后台构建、MySQL 迁移、Mock 交易及一致性全部通过；真实浏览器长密码登录、管理员/商品运营/只读角色、默认下架、店铺配置保存刷新也通过，确认 T02 登录阻塞已关闭。
- 后续备份失败已定位为 Docker 自动创建备份父目录后部署用户无写权限。发布工具改为提前创建目录；备份在停后端前检查目录可写，并加入不可写时不得停止服务的回归用例。本地交付工具现为 23 项通过，真实恢复等待重跑。
- 容器演练保持使用已封存的镜像覆盖配置，避免后续验证命令意外按可变标签重建依赖容器；截图禁用过渡动画，避免保存未完成淡入的画面。
- 完整容器演练成功后另行归档精确镜像包及 manifest，临时保留 7 天，防止已验收产物随运行器销毁；交付方需及时转存，附件中不包含环境文件、证书或数据库。
- 教程正文/HTML/新版 ZIP 已校准录入模式、默认下架、店铺展示名和回退范围；验收表改为完整迁移与本次证据，补 M1、成套恢复、告警和镜像一致性。变化截图继续按实际验收产物更新。

## 2026-11-14 完整隔离演练通过

- CI `43471572180`（源码 `f51c0ce`）的 delivery-gate 与 catalog-runtime 均通过。真实浏览器登录及角色、录入、完整迁移重跑、数据库和素材加密备份及隔离恢复、后端停止时就绪探测均通过；报告和经过验证的镜像包已归档。
- 复核发现 PR 默认 checkout 为 GitHub 临时合并提交，镜像包 manifest 记录该临时 SHA，无法直接匹配交付分支源码。工作流已改为检出 PR 实际分支提交并重跑；现有包仅作演练证据，不作为正式部署包。
- 客户资料收集表已更新为本次附件实际收到情况；无密钥值写入仓库。客户服务器接入、异机存储和告警送达、应用回滚、旧库副本、真实渠道及真机仍待实测，不能据隔离 CI 宣称最终交付。
- 教程仍有旧版演示截图待按候选版本更新；虚拟商品范围和其他技术收口任务继续按 2026-11-14 计划执行。

## 2026-11-14 后续技术收口继续实施

- 已核实实际分支提交 `4ceb782` 的 CI `43539949483` 全部通过；镜像附件名称同步使用分支提交，避免与临时合并 SHA 混淆。
- 数据库无迁移历史时在写入前拒绝升级，仅内部已验证空库初始化可建立基线；备份临时文件从创建即限制权限，以独占发布避免并发覆盖。
- 升级备份保持后端停止，要求独立存储挂载及备份密码；归档验证、加密副本和读回解密校验成功后才继续迁移。挂载检测不替代独立故障域核实；失败保留停写现场。
- 新增商品、直接类型修改、导入预检、上架、历史回退、公众列表/详情/首页和交易快照增加实物范围限制；未批量改动历史业务数据。历史非实物库存和履约范围仍需实际数据库盘点。
- 教程替换新增默认下架截图并新增店铺设置截图，HTML/ZIP 同入口生成并逐文件核对。截图来自隔离 CI，无客户信息。
- 本地交付工具29项测试通过，覆盖独立备份读回失败阻止迁移和正确执行顺序；后台类型检查通过，Java24的11模块 verify 通过；新加3项商品回归随构建执行通过。生产Java25及新增恢复应用启动演练待本次CI，不提前标通过。
- 定时备份模板调整为30分钟，60分钟有效性检查；保留策略、独立监控与实际告警、应用版本回滚、安全复核及生产环境接入继续待完成。

## 2026-11-14 授权后服务器检查及运维补齐

- 用户授权推进正式交付；已对客户域名做只读DNS及HTTPS检查，附件IP与当前解析一致，HTTPS返回宝塔默认建站页，SSH22可连接，8888在本次网络超时。这不证明面板实际使用8888或凭据可登录。
- 内存重读客户Word主文档确认没有URL、AppSecret或支付公钥ID；未输出密码、未尝试将宝塔密码用于SSH。用户确认暂时没有完整面板入口或SSH登录资料，服务器内部盘点和部署仍依赖补入口，继续其他工作。
- 新增rollback_release.py，校验目标发布记录、镜像包、环境配置与数据库迁移清单，拒绝跨结构自动回滚；保留数据库和素材。新增同版本重部署保留商品图片的CI烟测，不能当作跨版本回滚验收。
- 新增备份保留预览/执行及每日任务模板；清理前校验两个最新保留备份，保留48小时全量恢复点及30天每日副本。未在客户存储运行，未删除客户数据。
- 新增Linux运维互斥锁，避免发布、备份、恢复、保留与回滚同时进行。Windows回归33项通过，Linux互斥用例交CI；完整新增容器演练仍待本次版本结果。
- 223fc1d的delivery-gate已通过，catalog-runtime进行中；后续版本还需重新验证。跨版本回滚、安全复核、岗位教程、生产配置接入和真实渠道验收未完成。
- 继续复扫本地生产JAR：103个依赖坐标、无未识别项，仍保留原两组报告；后台生产依赖audit未发现已知漏洞，适用功能边界检查通过。主交付手册已纠正旧迁移门槛和直接覆盖生产库的恢复示例。
- 统一18章教程补齐商品运营、客服发货、售后、财务和故障反馈步骤，保留catalog与commerce阶段说明；HTML和ZIP由同一正文生成。真实客户培训和渠道操作尚未执行。

## 2026-11-14 前后端功能全面检查实施

- 新规格与计划functional-verification记录本次功能审查、缺陷整改及证据边界；报告在acceptance/2026-11-14-full-functional-review.md。
- 发现并修复支付查单工具未导出、预支付断网等待、HTTP失败误当成功、上传响应解析/加载清理、多图上传并发与重复提交、支付入口参数误导和取消提示、购物车失效商品全选及包邮提示与实际规则不一致。
- 发现地区接口仅4省且虚构区县，为交付阻断；已替换MIT固定版本离线31省/342市/3061区县数据，校验完整性与层级，保存地址使用规范名称、兼容旧短编码，未覆盖旧地址。来源许可证和维护说明随代码保留。
- 评价资格改以本人已完成订单为准，商品随后下架仍可评价；上传增加文件内容与MIME匹配，评价图片限制4张且来自受控上传路径。后端针对性测试已补。
- 小程序源码行为测试接入CI；本地首轮后端170项通过，后台typecheck/build通过，HBuilderX5.07开发编译成功。新增完整地区/运费用例继续复验。静态契约与工具测试通过不代替真机。
- 基线6417113的CI43573434952两项完整通过；本轮修改须重新提交和实际运行，不沿用其结论。新增隔离HTTP场景覆盖重复下单不重复扣库存、跨用户订单/地址/支付/售后拒绝和下架后订单评价。
- 真实微信支付物流、真机与客户环境仍待接入，不能承诺未知环境永远零缺陷或提前签收。
- 本轮最终本地结果：Java24全11模块verify成功，173项测试零失败/错误/跳过；小程序19项源码行为测试通过，全部3061区县层级通过后端回归。HBuilderX于16:15重新开发编译成功。交付工具33项通过，1项Linux专用测试交CI。
- d729d33的CI43575179992两项全部成功，Linux工具34项、小程序19项、Java25、后台构建、迁移、隔离交易及一致性、完整容器恢复和同版本回滚烟测通过。新增最后一件库存并发和重复支付/越权场景已实际执行。精确镜像与报告归档关联d729d33，不使用后续文档提交假冒该产物源码。
- 微信开发者工具登录态可用，已通过官方自动化SDK执行5页前端测试夹具空态烟测，报告与依赖留忽略目录；不作为客户后端或真机证据。96项完整真机用例、跨版本回滚、客户服务器和真实微信/物流仍待验证，完整交付未放行。

## 2026-11-18 后台整改与客户交付分支合并

- 整合 `5cece9b` 的后台权限、库存和中文修复，以及 `3b8aa33` 的交付模式、动态店名、备份部署与交易验收。
- 登录优先采用当前账号有权访问的交付首页，按授权菜单回退。旧商品正常保存时可补建默认规格，历史快照回退继续保护价格、库存和规格集合。
- `V20261118_01` 纳入发布迁移清单。图文教程从合并后的正文生成 11 月 18 日阅读版及压缩包，历史验收记录继续对应各自验证的版本。
- PR #62 的首次交付门禁在后台生产依赖审计报出 `picomatch`。后台通过 Vite 使用 Vue Motion 的 Vue 插件，移除仅由其 Nuxt 入口使用的可选 `@nuxt/kit` 依赖，继续执行原有审计门禁。

## 2026-11-24 服务器部署与小程序发布教程

- 新增 `docs/deployment/操作教程.md`，覆盖宝塔 80/443 端口冲突处理、Docker 与 Python 交付环境、catalog 预演部署、日常更新与镜像回滚、小程序体验版/正式版发布流程。
- 明确预演部署（服务器现场构建）与正式交付（固定镜像包 + 加密备份）的边界；当前尚未在客户服务器实际执行，教程中的命令需按真实环境逐项验证。

## 2026-11-25 腾讯云 catalog 预演部署实测成功

- 在腾讯云轻量服务器（OpenCloudOS，2 核 1.9Gi，`/www/shop`）完成 catalog 预演部署：MySQL、Redis、backend、admin、nginx 五容器全部启动，`/healthz` 返回 `ok`，`/readyz` 返回 `{"status":"UP"}`。
- 构建阶段修复两个问题：构建容器 DNS 不可用导致 `repo.maven.apache.org` 解析失败；后端 Dockerfile 未复制 `.mvn/settings.xml`。已给 `/etc/docker/daemon.json` 合并 `dns` 配置，并在 Dockerfile 的 `WORKDIR /app` 后增加 `COPY .mvn/settings.xml /root/.m2/settings.xml`，确认 `maven.aliyun.com` 返回 IPv4 后走阿里云镜像重建。
- 后端镜像 `shanpu/backend:local` 与管理后台镜像 `shanpu/admin:local` 均构建成功；数据库已初始化，管理员密码为 `.env.prod` 中的 `DELIVERY_ADMIN_PASSWORD`。
- 待办：浏览器登录 `https://bhtjl.top/` 验证后台、配置小程序合法域名并发布体验版、按需填写 `WX_MA_SECRET` 以启用真实微信登录、配置备份定时任务、测试完成后切 commerce 模式。
- 将 `docs/deployment/操作教程.md` 重构为按角色划分的操作手册：删除预演/正式路线背景与原理说明，改为“客户日常操作 / 服务器运维 / 备份 / 代码更新 / 小程序发布 / commerce 切换 / 交接清单”，并明确客户只能改后台内容，代码更新由开发团队发版。

## AI 工作流指南

> 2026-11-18 人工验收续验：第 8 至 13 步记录已补入 WPS，保留全部 13 张截图，9 页排版检查通过。第 12 步更新及库存流水已核对，第 13 步两张截图确认批量上下架均成功 2、失败 0。跨电脑图片访问待部署后补验，微信端核对继续暂缓。

> 第 11 步文件及结果：按用户明确指定修改下载目录的「商品导出.csv」，两行商品组编码为 IMPORT1118、商品名称为「导入验收商品1118」，SKU 编码分别为 IMPORT1118-250 和 IMPORT1118-500。用户完成导入后，后台读回 250g 售价 19.90 元、市场价 29.90 元、库存 10；500g 售价 29.90 元、市场价 39.90 元、库存 20，商品汇总库存 30、状态下架。

> 第 12 步通过：商品 ID 240009 及两条 SKU 编号保留，250g 售价 21.90 元、库存 12，500g 售价 31.90 元、库存 22；汇总库存 34，状态下架。两笔库存流水分别为 10 → 12、20 → 22，原因为「商品导入批量更新」。

> 第 12 步文件准备：按用户指定修改下载目录的「商品导出 (1).csv」。原文件含全部商品 28 条规格，已留备份，修改后的文件仅包含商品 240009 的两条完整 SKU；其他目标字段保留，21 列及 UTF-8 BOM 校验通过。用户已执行更新导入。

> 第 13 步通过：用户对「验收单规格商品1118」（240007）和「导入验收商品1118」（240009）执行批量上架及批量下架，两张截图均显示总数 2、成功 2、失败 0。后台只读核对两件商品最终均下架，价格、库存分别保持 19.00 元及 10、21.90 元及 34；已补入验收文字和两张图注。

> 第 14 步待验：仍选商品 240007、240009，批量调价选「固定金额」、调整金额 1.00 元，先预览再确认。预期单规格售价 19.00 → 20.00 元；导入商品两 SKU 分别为 21.90 → 22.90 元、31.90 → 32.90 元，商品汇总价 22.90 元。库存 10、34 和下架状态保持，待用户执行及截图后登记。

> 用户要求先提交推送，第 14 步留到 2026-11-19 继续，本轮未执行批量调价。第 1 至 13 步共 12 项通过，第 5 步微信端核对暂缓。提交前独立审查无阻塞问题，Secret 扫描和 `git diff --check` 通过；本轮同版本完整数据库迁移及乱码回归测试已通过，Word 完整性、13 张截图和未误记第 14 步通过的检查通过。

> 2026-11-24 续验：按用户要求将第 14 步定为 PR #62 合并后回归验收，已在人工验收文档中登记为待验收。批量调价留待后续。已使用与合并提交 `adf37bf` 内容一致的工作树启动后台和后端，沿用原验收数据库及素材。后台登录页返回 HTTP 200，后端健康检查为 UP，录入模式已生效。先验证商品运营账号的登录落点。

> 第 14 步角色登录续验：用户截图确认「本机验收商品运营」账号进入商品列表，列表数据已加载，页面无 403。下一项验收只读账号的登录落点及商品维护权限。原验收库已有「只读账号」角色，当前没有启用的该角色账号。

> 第 14 步只读账号验收通过：通过后台创建本机账号 `accept_readonly`，仅授予「只读账号」角色。浏览器用 32 位初始密码登录后直接进入商品列表，搜索「导入验收商品1118」返回 1 条，页面无维护按钮。调价预览接口返回 HTTP 403。

> 第 14 步素材角色续验：创建仅有会话与素材查看权限的 `accept_material`，四个本地测试账号已登记在 [本地验收账号](../acceptance/本地验收账号.md)。原验收库缺少 `shop_display_config`，素材列表返回 HTTP 500。四条不同的历史校验和均与原验收提交 `5cece9b` 的 SQL 匹配。隔离副本采用匹配历史的原始 SQL 和合并后的新增迁移，应用两条增量迁移后复跑无变更。浏览器复测登录直达素材库，返回 10 条素材，无上传和删除入口，商品列表接口返回 HTTP 403。原验收库未执行迁移。

> 第 14 步原验收库升级及交易模式登录：用户授权后，停后端并备份 `shop`，随后使用匹配 61 条原有校验和的迁移集补齐 `20261104_01`、`20261104_02`。原历史记录及八张核心表校验和一致，重复迁移无新增。恢复本地交易模式后，浏览器验证 `accept_readonly` 登录直达数据看板，五个看板接口全部成功。`accept_material` 在原库打开素材库，读回 10 条，原 HTTP 500 已消失。

> 第 14 步继续验收：用户截图确认交易模式下只读账号进入数据看板。原验收库的已有商品均有规格，已单独准备下架测试商品「验收旧商品补规格1124」（240010），基线售价 19.00 元、库存 10、有效 SKU 0 条。下一项由用户从商品列表编辑该商品，验证库存修改原因和单规格保存补建默认 SKU。

> 第 14 步默认规格补建通过：用户保存后，商品 240010 新增一条默认 SKU（240076），售价 19.00 元、市场价 29.90 元、库存 12，商品仍为下架。新 SKU 的期初库存流水记录 0 → 12，备注为「旧商品默认规格验收」。同时修复价格与库存区域的标签换行，已在本地验收前端及项目工作区应用，浏览器覆盖 390–1920 像素并通过类型检查。后续使用 21:25:03 的「保存商品」记录验证规格集合变化时拒绝回退。

> 第 14 步规格变化时拦截回退通过：用户截图显示「规格集合已变化」提示；后台读回商品 240010 仍下架，默认 SKU 240076、售价 19.00 元、市场价 29.90 元、库存 12、销量 0，库存流水仍为 1 条。下一项验证同一 SKU 下回退展示字段时保留当前售价和库存。

> 第 14 步展示字段回退通过：用户截图及后台读回确认商品 240010 名称恢复，SKU 240076、售价 20.00 元、市场价 29.90 元、库存 13、销量 0、下架状态均保留。快照 12 已标记回退，库存流水仅保留原两条合法变动。原库升级后抽查商品名、分类名和店铺名中文正常。已用 HBuilderX 编译合并版微信小程序，产物使用本机后端，商品接口返回 17 条；微信开发者工具要求重新登录，下一项先恢复模拟器，再验下单后取消支付。

> 用户调整验收顺序，先做管理后台，暂缓小程序支付与售后联调。后台先补批量调价，已核对测试商品 240007 售价 19.00 元、库存 10，240009 两条 SKU 售价 21.90、31.90 元、汇总库存 34，两件商品均为下架。之后继续批量库存、分类与排序等后台人工验收。

> 批量调价人工验收通过：正式结果截图显示 240007、240009 成功 2、失败 0。后台读回 240007 售价 20.00 元、库存 10；240009 两条 SKU 售价 22.90、32.90 元，库存 12、22，汇总库存 34。两件商品仍下架，误选预览过的 240008 价格和库存仍为 19.90 元及 30。下一项沿用 240007、240009 验证每条 SKU 批量增加 1 件及库存流水。

> 批量调库存人工验收通过：用户截图显示成功 2、失败 0。后台核对三笔「批量库存验收」流水，SKU 240071 为 10 → 11、240074 为 12 → 13、240075 为 22 → 23。商品 240007、240009 汇总库存分别为 11、36，售价 20.00、22.90 元，两件仍下架。下一项批量分类，原分类分别为「营养食品」「药膳食材」，目标为「药食滋补 → 胶类滋补」。

> 批量分类人工验收通过：用户截图显示成功 2、失败 0；后台确认 240007、240009 分类均为「胶类滋补」，售价、库存、下架状态均保持。下一项沿用两件测试商品，将排序值由 0 批量调整为 37，保存后读回验证。

> 批量排序人工验收通过：用户截图显示成功 2、失败 0，后台读回 240007、240009 排序值均为 37，分类「胶类滋补」、售价 20.00 和 22.90 元、库存 11 和 36、下架状态均保持。下一项为店铺展示设置，原展示名「陕铺」，Logo、简介和客服联系方式均为空。

> 人工验收 Word 已补录第 14 至 18 步及用户提供的 10 张截图，原 13 张截图和前 13 步文字已核对保留。第 14 步按角色登录、默认规格、拦截回退、展示字段回退和旧库升级分小节，后台部分通过，小程序联调和数据库与素材成套恢复待验。第 15 至 18 步依次记录批量调价、库存、分类、排序。下一步从第 19 步店铺展示设置继续，当前展示名「陕铺」。

> 用户将店铺展示设置留到小程序联验，第 19 步改为后台高风险操作审计。已查到商品运营账号 `accept_product` 的批量调价记录 596（21:37:45），涉及 240009、240007，结果成功、风险为高，保留变更前后快照，待后台界面人工核对。

> 第 19 步后台审计部分通过：用户截图确认可筛选高风险调价日志，角色快照为 `PRODUCT_OPERATOR`，业务编号与结果正确。读取记录 596 后确认「变更前」「变更后」均为相同请求摘要，未显示实际调价前后售价，此项待补验。Word 已补录第 19 步及两张截图，核对保留第 1 至 18 步和原 23 张截图。第 20 步先验收后台优惠券模板保存读回。

> 第 20 步优惠券模板保存与禁用通过：验收券 10004 门槛 100 元、优惠 10 元、总量 10、每人限领 1、领取后 7 天。原请求选择禁用，但后端保存时遗漏状态，导致使用数据库默认启用。已修复优惠券新增和编辑时写入有效状态，隔离副本验证显式启用、禁用、编辑禁用、默认保持启用及拒绝无效状态，17 项优惠券服务测试通过。本地验收服务已切换到修复版，原验收券已禁用、已领 0。Word 已补录第 20 步及两张截图；领券和结算抵扣留待小程序联验。下一项为后台包邮规则保存读回。

> 第 21 步包邮规则保存与停用通过：用户截图和后台读回确认规则 2「验收满199包邮」基础运费 10.00 元、免邮门槛 199.00 元，起止时间为空、状态停用。规则 1「默认运费规则」仍启用。Word 已补录第 21 步及截图。结算运费留待小程序联验，下一项先验证后台满减活动设置保存和读回。

> 第 22 步满减活动保存通过：活动 10004「验收满200减30」门槛 200 元、优惠 30 元、优先级 10，状态为启用。按用户要求记录实际有效期 2026-12-01 00:00 至 2026-12-07 00:00，无需调整时间或补验。Word 已补录第 22 步及用户截图；结算抵扣随小程序联验。

> 第 23 步准备验收后台日终对账详情和导出。现有本地演示批次 2（2026-08-21）有 1 条待处理金额差异，本地 54.80 元、渠道 55.80 元；批次本地支付为 239.20 元、退款为 59.80 元、净收入为 179.40 元。

> 第 23 步日终对账详情通过：用户截图显示演示批次 2 的汇总及唯一一条待处理金额差异，与后台读回一致。按用户要求将 CSV 导出留待后续验收。第 23 步及截图已写入 Word。

> 用户手动重算 8 月 21 日，日期内符合条件的支付和退款均为 0 条，因此同日演示批次被重算为 0 元。第 24 步改用 8 月 22 日现有演示批次 3 的待处理状态差异（差异编号 2），从列表详情进入并提交处理备注。

> 第 24 步对账差异处理通过：用户截图显示差异 2 已处理，后台确认处理人 `admin`、时间 23:08:37、备注「本地演示差异验收，已核对状态」。Word 已补录第 24 步及截图。下一项验证商品运营账号对日终对账的权限限制，使用 `accept_product` 请求对账列表已返回 HTTP 403，待页面核对。

> 第 25 步商品运营财务权限限制通过：用户截图确认直达日终对账时显示 403，后台对账列表接口亦返回 HTTP 403。Word 已补录截图。第 26 步准备本地客服账号 `accept_order`，仅授予订单客服角色并登记到本地验收账号文档。后台验证订单列表请求成功且当前无订单，商品调价预览返回 HTTP 403，待用户核对页面。

> 第 26 步订单客服权限限制通过：用户截图证明直接访问商品编辑页显示 403，浏览器实测补充了订单列表能打开的证据，当前无订单。Word 已补录两张截图。第 27 步已准备 `accept_finance`，仅授予财务角色，账号与测试密码已登记。接口验证可查询 3 条日终对账演示批次，发货接口返回 HTTP 403，待用户核对页面。

> 第 27 步财务账号权限限制通过：用户截图显示财务账号可打开支付异常页、直接访问订单管理显示 403。浏览器确认日终对账能展示 3 条演示批次，发货接口返回 HTTP 403。Word 已补录两张截图。第 28 步用支付异常演示记录 `PDEMO202608060005`（异常编号 2，金额不一致）验证筛选、人工处理及备注，关联支付单未载入本地库，支付单详情与渠道同步留待交易联验。

> 第 32 步已准备本地演示订单 ACCEPT202611250032。订单含同仁堂枸杞 2 件，模拟实付 49.00 元，状态待发货。已用订单客服账号核对列表仅返回 1 条、详情可读、CSV 含同一订单且手机号和地址已脱敏，待用户在页面完成手工验收。

> 第 33 步准备验收单笔与批量发货。单笔沿用 ACCEPT202611250032，批量使用 ACCEPT20261125003301 和 ACCEPT20261125003302。已用订单客服账号预校验两行 CSV 全部通过，三笔订单仍为待发货，待用户操作并核对待收货状态与物流单号。

> 第 33 步后台读回通过：ACCEPT202611250032、ACCEPT20261125003301、ACCEPT20261125003302 均为待收货，三笔顺丰测试物流单号与单笔和批量导入值一致。

> 第 34 步已准备本地仅退款售后单 RACCEPT202611250034，对应订单 ID 5，金额 20.00 元，状态待审核。订单模拟支付，预扣下架验收商品 240010 的 SKU 240076 库存 1 件并记流水，供模拟退款回补。已用管理员核对待审核列表，待用户审核。

> 第 34 步后台读回通过：RACCEPT202611250034 已通过 mock 渠道退款 20.00 元，关联订单支付状态为已退款，测试 SKU 240076 库存由 12 回补至 13。

> 2026-11-25 修复运行监控订单追踪 HTTP 500。审计表 sys_operation_log 不含 deleted 字段，删除该查询中的错误过滤条件。Java 25 Maven 构建和 175 项测试通过，数据库副本验证存在的订单可追踪并读取审计记录，含订单号的监控汇总正常，不存在的订单返回空。原验收后端重启被工具审批拦截，验证服务使用 8086。

> 第 35 至 37 步准备：原库已用财务账号读回支付单 PACCEPT202611250032 与退款单 MOCK-RACCEPT202611250034。副本同步验证支付单显示「非微信支付渠道，无需查单」，模拟退款渠道状态为 SUCCESS。店铺当前展示名为「陕铺验收」，简介为空，先验后台保存读回，截图后恢复原简介。三步均待用户在原验收后台完成。

> 第 35 至 37 步原库读回：支付同步说明为「非微信支付渠道，无需查单」，本地仍已支付；模拟退款同步后渠道状态为 SUCCESS，本地仍已退款；店铺展示设置两次保存成功，原展示名「陕铺验收」和空简介已恢复。按用户要求第 19、23 步跳过补验，真实微信渠道随联验。

> 2026-11-25 运行监控订单追踪修复已推送至远端 main（666bd28），远端分支提交已核对。本轮人工验收 Word 与过程记录留在本地。

> 2026-11-25 人工验收归档：本地管理后台已验收至第 37 步，文档包含 48 张截图，本 次随验收过程记录一并提交。第 19、23 步按用户要求跳过补验，真实微信和小程序实机留待联验。

> 2026-11-27 生产环境代码更新至 78cc50e。仓库内 Preparation 需求文档与 PDF 截图占 230MB，服务器 git 拉取长期无进展，改用本机 git archive 排除该目录的 30MB 快照上传覆盖 /www/shop（覆盖前备份 .env.prod 与 deploy/secrets）。核对 sql/migrations 最新迁移与库中 schema_migration_history 最大版本同为 20261118_01，无需补迁移。后端在服务器 --no-cache 重建成功，编译 80 个源文件、峰值内存 1.2G、耗时约 80 秒。

> 2026-11-27 管理后台构建的两套结论：在 2 核 1.9G 服务器上执行 docker compose build admin 会因 Vite 打包峰值超过 2G 触发 swap thrashing，表现为端口可连但 sshd 无 banner、宝塔面板无响应，只能控制台重启（两次实测均复现）。改为本机 Mac 执行 pnpm build（12.9 秒、3.3MB），上传 dist 后在服务器仅做 COPY 组成 nginx 镜像（0.9 秒），up -d --no-build 后五容器全部 Healthy，/readyz 返回 UP、admin 首页 200、/app-api/goods/count 返回 6，后台登录与商品改价保存均通过。后续前端更新固定走本机构建，服务器禁止 build admin。

> 2026-11-27 管理后台构建链路改造：新增 shop-admin/Dockerfile.prebuilt（只 COPY dist，镜像内不含 Node），docker-compose.prod.yml 的 admin 服务改指该文件；.dockerignore 不再忽略 dist 以使 COPY 生效；构建型 Dockerfile 顶部加注释禁用低内存服务器。本地实测 build 耗时 0.2 秒，镜像内 index.html 入口 JS 为 index-DbhZ_PPz.js，与本机 dist 一致。改造后服务器上 build admin 成为安全操作（dist 缺失时 COPY 立即失败，不会进入打包），操作教程 5.3.2 同步简化为：本机 build → 解压到 shop-admin/dist → build admin → up -d --no-build admin。

> 2026-11-27 排查「服务器后台看不到订单管理、同事本地能看到」：未改代码。菜单权限来自登录接口返回的 permissions（经 filterNoPermissionTree 过滤路由），存于浏览器 localStorage；本地实登 admin 返回 44 条权限、含 trade:manage 与 trade:order-read，SUPER_ADMIN 在库中持 25 个 trade 权限。用户退出后台重新登录后菜单恢复，确认根因为换包后沿用旧登录态。已在操作教程 5.5 补一条：更换前端包后所有人必须重新登录。

> 2026-11-27 小程序 Logo 改为后台可配：新增 utils/image.js 的 shopLogo()/bindShopStore()，由 main.js 注入 store 并挂到 Vue.prototype.$shopLogo；改造 6 处写死 /static/images/logo.png——首页导航、授权登录页、会员中心头像、个人资料头像、“我的”页头像、游客态头像；图片加载失败兜底通过 module.exports 的 FALLBACK_IMAGE getter 动态返回店铺 Logo，10+ 个页面无需逐个改造。后台保存仍限定素材库地址（非素材库 URL 返回 400）。本地实测：登录取 token → POST /admin-api/system/shop 保存 → GET /app-api/index/shop-config 回读到 logoUrl；生产接口已返回 displayName=陕铺、logoUrl 为空（走本地兜底）。名称方面代码层三处（manifest.name、pages.json 全局标题、project.config.json projectname）已为“陕铺”，微信内显示的名称与图标仍需微信公众平台修改，tabBar 图标只能本地图片。

> 2026-11-27 店铺 Logo 本地联调放行：dev 素材地址为 http://127.0.0.1:8085/...，而 ShopDisplayController 原写死 https 正则，导致本地「选素材 → 保存 Logo」必然 400。改为 @Value("${shop.display.logo-url-pattern:...}") 可配置，默认仍只接受 https（prod/staging 不配置即走默认值）；application-dev.yml 放行 127.0.0.1 与 localhost 的 http，外链 http 仍被 400 拦截。本地实测：选素材保存成功、shop-config 回读一致、小程序首页与「我的」页头像及授权登录页三处同步更新。另将 shop-backend/.runtime-uploads/（dev 素材落盘目录）加入 .gitignore。

> 2026-11-27 三项运营能力开发：下单通知、订单履约状态、运费可配置。新增迁移 V20261127_01（trade_order 加 fulfillment_status 与物流公司/单号/备注）、V20261127_02（shop_notify_config、shop_order_notify_log）、V20261127_03（product_spu 加 freight_base_fee/freight_free_threshold）、V20261127_04（默认包邮规则 199 元门槛/10 元运费），均已在本机 dev 库执行。

> 2026-11-27 下单通知：trade 模块内新增 ShopNotifyConfigService（配置读写、授权码掩码、超管校验）与 OrderNotifyMailService（@Async 异步、JavaMailSenderImpl 运行时按库内配置构造 465 SSL / 587 STARTTLS、发送结果写 shop_order_notify_log、失败不影响支付），TradeOrderService.markPaid 成功后触发；后台接口 /admin-api/trade/notify-config 的 GET/save/test 与 /logs，SMTP 参数全部存库，不读取 .env。管理后台新增「系统设置 → 通知设置」页；数据看板新增红色提醒卡片（待备货/待揽收数量 + 待处理订单表格）与 /admin-api/dashboard/pending-fulfillment 接口。本地实测：未配置 SMTP 时开启总开关返回 400、非法邮箱返回 400、保存后 GET 回显 ******、通知日志分页正常。

> 2026-11-27 履约状态：新增 TradeOrderFulfillmentService 状态机（0 待备货/1 备货中/2 待揽收/3 已发货/4 已签收/5 物流异常），标已发货强制要求物流公司与单号（[A-Za-z0-9-]{6,32}），发货联动 status=2、签收联动 status=3 并写完成时间；订单列表与详情返回 fulfillmentStatus/Text，orderStatusText 对已支付未完成订单优先展示履约文案（小程序无需改造展示）。后台订单页新增「履约进度」列、状态弹窗与详情内变更入口。本地实测：无单号发货 400、0→1→2→3→4 全链路成功、已签收退回备货中被 400 拦截。

> 2026-11-27 运费可配置：全局运费仍由「营销管理 → 包邮规则」维护（marketing_shipping_rule，单位分）；product_spu 新增单品运费与单品包邮门槛，NULL 表示跟随全局，多商品下单按单品分别计算后取最大值，运费计算不再读取 .env。后台商品表单新增「运费设置」卡片（元↔分转换、留空跟随全局），saveProduct 增加 syncFreightRule 参数以便显式清空为 NULL，导入链路沿用 4 参重载不受影响，并补充 0~1000000 元范围校验。本地实测：商品 1 保存运费 8 元/门槛 88 元后详情与库内一致，清空后两列恢复 NULL。

> 2026-11-27 本机 dev 库缺失 admin_operation_snapshot（迁移 V20260829_02），导致商品保存虽落库但接口返回 500「系统异常」。已按仓库迁移文件补建该表，保存接口恢复 code=0；该表为商品/内容操作快照与回退功能依赖，正式库不受影响。后端 mvn install 全绿（trade 103 项测试），管理后台 vue-tsc 无错误。

> 2026-11-28 三项运营能力已上线生产（https://bhtjl.top/）：按「停后端 → 四个迁移 → 启动新后端 → 更新 admin 静态包」的顺序执行，迁移 20261127_01~04 全部成功，schema_migration_history 最大版本为 20261127_04；后端日志 Started ShopServerApplication 9.565 秒、/readyz 返回 UP，迁移清单强校验通过；admin 走本机 pnpm build + Dockerfile.prebuilt 组装（镜像 abc3144ccc06），入口 JS 为 index-DM9OYMFN.js；五容器全部 Healthy，goods/count 返回 6、后台首页 200、未登录 admin-api 返回 401。回滚镜像 shanpu/backend:pre-20261127 与 shanpu/admin:pre-20261127 保留。小程序发行后用 CLI 上传 1.1.0（644.3 KB）并设为体验版，线上版本仍为空，需客户在公众平台提交审核后发布。

> 2026-11-27 一笔真实退款在渠道侧失败：日志为 status=403 errorCode=NOT_ENOUGH，售后单 R1795771948287bac3073829d0 的重试 attempts 1/2/3 均失败。结论为商户号可用余额不足（当日收款 T+1 未结算），非代码或证书问题；处置方式为等结算或充值后点「同步/重试」，不可用「人工处理」代替真实退款。

> 2026-11-28 新增客户向管理后台用户手册：`docs/delivery/陕铺商城管理后台用户手册.md`，1135 行，按大类分 10 章（快速入门、数据看板、商品管理、交易管理、营销管理、内容管理、会员中心、系统管理、日常运营流程、FAQ）+ 附录 A~D（状态对照、菜单与权限、数据口径、使用与支持）。内容逐项对照 v1.1.0 线上路由与页面源码编写，覆盖字段必填、按钮语义、状态流转、运费优先级（单品覆盖全局、金额低于门槛收基础运费）、售后两类型三阶段、退款异常编码、SMTP 通知配置、角色权限与超管保护等。手册只讲后台，不含小程序买家端操作。同日新增 `docs/delivery/生成用户手册阅读版.py`，一键产出 HTML（侧栏目录 + 打印样式）、PDF（Chrome 无头渲染，A4 共 40 页）与 Word（pandoc 转换后统一微软雅黑正文/标题、A4 页边距、表格边框与表头底纹、标题分页、页脚页码）；修改 md 后重跑脚本即可同步三种格式。

> 2026-11-28 新增客户向《陕铺商城交付后维护手册》：`docs/delivery/陕铺商城交付后维护手册.md`（396 行，PDF 16 页），只写交付后客户需执行的到期维护动作：HTTPS 证书（推荐腾讯云 1 年 DNS 验证证书，並说明宝塔 90 天证书因 80 端口已由 Docker nginx 接管、acme 文件验证会失败，需先手动续签验证否则改用腾讯云）、数据库每日备份（宝塔计划任务 + 保留 14 天）、微信支付商户证书（文件名中 20261112 为申请日，5 年约 2031-11 月到期，到期前 3 个月用证书工具重新申请并替换 apiclient_key.pem + 更新 WECHAT_PAY_MERCHANT_SERIAL_NO 后 up -d backend）、其他到期项（服务器/域名/小程序年审）、账号钥匙清单与报障渠道；脚本类内容集中到附录 A 供一次性粘贴，附录 C 为交付当天 30 分钟验收清单，全文不依赖原开发团队。交付时用 openssl s_client 实测线上证书：签发方 TrustAsia DV，有效期 2026-11-12 至 2027-02-10（共 90 天），已写入手册作为明确更换截止点。同日将 `生成用户手册阅读版.py` 改为支持传入 md 文件名参数。

> 2026-11-29 新增客户培训 PPT：`docs/delivery/陕铺商城使用与维护培训.pptx`（44 页，16:9），面向不懂 IT 的客户现场教学，分三部分：① 后台日常操作（登录、8 个菜单、数据看板、商品六区块与运费填法、库存分类、内容装修、订单发货与 6 种履约状态、售后两条路径、NOT_ENOUGH 退款失败处置、营销三种活动、会员评论、系统设置、日月周节奏、5 条 FAQ）；② 服务器与宝塔（系统四块组成、腾讯云控制台找实例/续费/监控、宝塔打开方式与 6 个入口、健康阈值、文件管理器、计划任务备份）；③ 到期维护（HTTPS 2027-02-10、每日备份、微信支付证书 2031-11、其他续费项、账号清单、报障渠道、交付当天 30 分钟清单）。每页均带演讲者备注。生成脚本 `docs/delivery/生成培训PPT.py` 采用数据驱动 + 八种版式（cover/section/agenda/bullets/table/cards/steps/end），改内容只需改 SLIDES 列表后重跑；python-pptx 装在仓库根 `.pydeps`（已加入 .gitignore）。已逐页离屏渲染核对排版，修正了四步步骤页大面积留白（改竖排）、表格垂直居中、⚠ 缺字、长路径断行等问题。

> 2026-11-29 交付文档用词正式化：按客户要求清除「命根子」等口语化表述，统一改为「三份关键文件」；同步将「丢了会怎样 / 别忘了续费 / 最容易配错 / 最高频问题 / 什么算正常 / 改首页不用找技术 / 三件到期会出事的事」等标题与表头改为「丢失后的影响 / 按期续费 / 五种填写方式 / 处理流程 / 健康指标判断 / 首页内容自行维护 / 三项到期风险」，并重新生成维护手册 HTML/PDF/DOCX 与培训 PPT；对 md/py/html/pptx/docx/pdf 全文检索确认 0 残留。

> 2026-11-29 维护手册移除数据库备份章节：客户已在宝塔中自行配置好每日备份任务，故删除第二章「数据库备份」（2.1 为什么必须做、2.2 设置每日自动备份、2.3 每周检查、2.4 每月下载）与附录 A.2 备份 Shell 脚本；原 2.5 升为第二章「三份关键文件（丢失后无法恢复）」，第 0 章改为「长期维护只有两件事」并在开头保留一句「数据库每日自动备份已在交付时配置完成」，附录 A 仅留证书自动同步脚本，附录 C 验收清单由 3 项改为 2 项（约 15 分钟）。培训 PPT 同步删除「计划任务：让服务器每天自动备份」「数据库备份：设置一次，长期有效」两页，页数 44 → 42，「三项到期风险」改为「两项到期风险」，交付清单 5 项改 4 项，并重生成维护手册 HTML（27 KB）/ PDF（14 页）/ DOCX（22 KB）。校验：md/html/docx 与 pptx 全文检索 shop-backup、mysqldump、附录 A.2 均为 0。

> 2026-11-29 维护手册又补充备份文件位置（客户反馈「要知道每日备份文件在哪」）：第二章改为「数据与关键文件」，新增 2.1「每日备份文件在哪里（每周看一眼）」——宝塔「文件」→ `/www/shop-backup`，文件名形如 `shop-2026-11-29.sql.gz`，保留 14 天，附「正常 / 几天前 / 0 KB」三种情况判断表与每月下载到电脑的要求；原「三份关键文件」降为 2.2。第 0 章句末加「文件位置见第二章 2.1」，附录 C 恢复为 3 项（新增「找到每日备份文件」）。PPT 同步新增「每日备份文件在哪看」4 步竖排页（第 31 页，共 43 页），宝塔 6 入口中计划任务说明改为「每日自动备份、证书同步等定时任务」。注意：备份任务的配置步骤与 Shell 脚本仍不入手册（客户已在宝塔自建），只保留查看与下载。

> 2026-11-29 小程序搜索框异常图标修复：首页与分类页搜索框左侧显示的圆形「×」来自 `static/images/icon-search.png`（该文件实际内容与 `clear_input.png` 相同，均为清除按钮图标，属初始素材拷错）。已删除 `pages/index/index.vue` 与 `pages/catalog/catalog.vue` 中的 `<image class="search-icon">` 节点及对应 `.search-icon` 样式，搜索框改为纯文字，flex 布局不变；全仓检索确认无残留引用。图标文件本身保留未删（已无引用），后续若需放大镜需重新提供正确图标。

```
开始新对话时：
1. 读取本文件 → 了解当前在做什么
2. 读取对应的 plan 文件 → 了解具体步骤
3. 执行任务（写代码/测试）
4. 更新本文件的进度表 → 标记完成
5. 如当前 plan 所有任务完成 → 读取 spec → 规划下一个 plan

需要新增功能/阶段时：
1. 读取 spec → 确认功能定义
2. 创建新的 plan 文件（plans/YYYY-MM-DD-planN-<名称>.md）
3. 更新本文件指向新 plan
```
