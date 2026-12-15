# LLD, HLD & FDE Interview Prep

For hands-on load and scaling experiments, see the [System Design Lab](./lab/README.md).

A structured, GitHub-tracked journey to master Low-Level and High-Level Design for system design interviews.

## Contents

- [LLD - Design Patterns & Problems](#lld---design-patterns--problems)
- [LLD - Additional Design Problems](#lld---additional-design-problems)
- [HLD - Core Concepts](#hld---core-concepts)
- [HLD - Design Problems](#hld---design-problems)
- [FDE - AI System Design Problems](#fde---ai-system-design-problems)
- [How I Track Progress](#how-i-track-progress)

> The original LLD/HLD list came from `LLD_HLD_Interview_Prep.xlsx`. The FDE track is curated separately. Progress is tracked in [`PROGRESS.md`](./PROGRESS.md) and via GitHub Issues.

## LLD - Design Patterns & Problems

| # | Pattern / Principle | Practice Problem | Category | Resource |
|---|---|---|---|---|
| 1 | S.O.L.I.D Principles | Core design principles (applies to all LLD problems) | Principles | [SOLID Principles Explained with Code - AlgoMaster](https://blog.algomaster.io/p/solid-principles-explained-with-code) |
| 2 | Strategy Pattern | — | Behavioral Pattern | [Strategy Pattern - AlgoMaster](https://algomaster.io/learn/lld/strategy) |
| 3 | Observer Pattern | Notify-Me Button Functionality | Behavioral Pattern | [Observer Pattern - AlgoMaster](https://algomaster.io/learn/lld/observer) |
| 4 | Decorator Pattern | Pizza Billing System | Structural Pattern | [Decorator Pattern - AlgoMaster](https://algomaster.io/learn/lld/decorator) |
| 5 | Factory Pattern | Parking Lot | Creational Pattern | [Design Parking Lot - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/parking-lot.md) |
| 6 | Abstract Factory Pattern | Snake and Ladder Game | Creational Pattern | [Design Snake and Ladder - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/snake-and-ladder.md) |
| 7 | Chain of Responsibility Pattern | Elevator System | Behavioral Pattern | [Design Elevator System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/elevator-system.md) |
| 8 | Proxy Pattern | Car Rental System | Structural Pattern | [Design Car Rental System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/car-rental-system.md) |
| 9 | Null Object Pattern | Logging System | Behavioral Pattern | [Null Object Pattern - Wikipedia](https://en.wikipedia.org/wiki/Null_object_pattern) |
| 10 | State Pattern | Tic-Tac-Toe Game | Behavioral Pattern | [Design Tic Tac Toe Game - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/tic-tac-toe.md) |
| 11 | Composite Pattern | BookMyShow & Concurrency Handling | Structural Pattern | [Design Movie Ticket Booking System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/movie-ticket-booking-system.md) |
| 12 | Adapter Pattern | Vending Machine | Structural Pattern | [Design a Vending Machine - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/vending-machine.md) |
| 13 | Singleton Pattern | ATM | Creational Pattern | [Design ATM - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/atm.md) |
| 14 | Builder Pattern | Chess Game | Creational Pattern | [Design Chess Game - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/chess-game.md) |
| 15 | Prototype Pattern | File System | Creational Pattern | [Prototype Pattern - AlgoMaster](https://algomaster.io/learn/lld/prototype) |
| 16 | Bridge Pattern | Splitwise | Structural Pattern | [Design Splitwise - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/splitwise.md) |
| 17 | Facade Pattern | Splitwise - Simplify Algorithm / Optimal Accounting Balance | Structural Pattern | [Design Splitwise - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/splitwise.md) |
| 18 | Flyweight Pattern | CricBuzz / CricInfo | Structural Pattern | [Design CricInfo - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/cricinfo.md) |
| 19 | Command Pattern | True Caller | Behavioral Pattern | [Command Pattern - AlgoMaster](https://algomaster.io/learn/lld/command) |
| 20 | Interpreter Pattern | Car Booking Service like Ola, Uber | Behavioral Pattern | [Design Ride-Sharing Service like Uber - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/ride-sharing-service.md) |
| 21 | Iterator Pattern | Online Hotel Booking System | Behavioral Pattern | [Design Hotel Management System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/hotel-management-system.md) |
| 22 | Mediator Pattern | Library Management System | Behavioral Pattern | [Design Library Management System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/library-management-system.md) |
| 23 | Memento Pattern | Traffic Light System | Behavioral Pattern | [Design Traffic Signal Control System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/traffic-signal.md) |
| 24 | Template Method Pattern | Meeting Scheduler | Behavioral Pattern | [Template Method Pattern - AlgoMaster](https://algomaster.io/learn/lld/template-method) |
| 25 | Visitor Pattern | Online Voting System | Behavioral Pattern | [Visitor Pattern - AlgoMaster](https://algomaster.io/learn/lld/visitor) |

## LLD - Additional Design Problems

| # | Problem | Category | Resource |
|---|---|---|---|
| 1 | Inventory Management System | LLD Problem | [Awesome Low Level Design - GitHub](https://github.com/ashishps1/awesome-low-level-design) |
| 2 | Cache Mechanism (LRU Cache) | LLD Problem | [Design LRU Cache - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/lru-cache.md) |
| 3 | LinkedIn | LLD Problem | [Design LinkedIn - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/linkedin.md) |
| 4 | Amazon (Online Shopping System) | LLD Problem | [Design Online Shopping System like Amazon - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/online-shopping-service.md) |
| 5 | Airline Management System | LLD Problem | [Design Airline Management System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/airline-management-system.md) |
| 6 | Stock Exchange System | LLD Problem | [Design Online Stock Brokerage System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/online-stock-brokerage-system.md) |
| 7 | Learning Management System | LLD Problem | [Awesome Low Level Design - GitHub](https://github.com/ashishps1/awesome-low-level-design) |
| 8 | Calendar Application | LLD Problem | [Awesome Low Level Design - GitHub](https://github.com/ashishps1/awesome-low-level-design) |
| 9 | Payment System (LLD) | LLD Problem | [Design a Digital Wallet Service - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/digital-wallet-service.md) |
| 10 | Chat Based System (LLD) | LLD Problem | [Design Pub Sub System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/pub-sub-system.md) |
| 11 | Food Delivery App like Swiggy and Zomato | LLD Problem | [Design Online Food Delivery Service like Swiggy - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/food-delivery-service.md) |
| 12 | Community Discussion Platform | LLD Problem | [Design a Social Network like Facebook - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/social-networking-service.md) |
| 13 | Restaurant Management System | LLD Problem | [Design Restaurant Management System - GitHub (ashishps1)](https://github.com/ashishps1/awesome-low-level-design/blob/main/problems/restaurant-management-system.md) |
| 14 | Bowling Alley Machine | LLD Problem | [Awesome Low Level Design - GitHub](https://github.com/ashishps1/awesome-low-level-design) |
| 15 | Rate Limiter (LLD) | LLD Problem | [Rate Limiting Algorithms Explained with Code - AlgoMaster](https://blog.algomaster.io/p/rate-limiting-algorithms-explained-with-code) |

## HLD - Core Concepts

| # | Topic | Category | Resource |
|---|---|---|---|
| 1 | Network Protocols - HTTP/HTTPS | Networking | [HTTP/HTTPS - AlgoMaster](https://algomaster.io/learn/system-design/http-https) |
| 2 | Network Protocols - TCP vs UDP | Networking | [TCP vs UDP - AlgoMaster](https://algomaster.io/learn/system-design/tcp-vs-udp) |
| 3 | Network Protocols - WebSockets | Networking | [WebSockets Explained - AlgoMaster](https://blog.algomaster.io/p/websockets) |
| 4 | Client-Server Architecture | Architecture | [Client-Server Architecture - AlgoMaster](https://algomaster.io/learn/system-design/client-server-architecture) |
| 5 | Peer-to-Peer (P2P) Architecture | Architecture | [What is Peer-to-Peer? - Spiceworks](https://www.spiceworks.com/tech/networking/articles/what-is-peer-to-peer/) |
| 6 | CAP Theorem | Core Concepts | [CAP Theorem - AlgoMaster](https://algomaster.io/learn/system-design/cap-theorem) |
| 7 | Microservices Architecture | Architecture | [The What, Why and How of Microservices - Medium](https://medium.com/hashmapinc/the-what-why-and-how-of-a-microservices-architecture-4179579423a9) |
| 8 | Important Design Patterns (SAGA, Strangler Fig) | Architecture | [Design Patterns for Microservices - Medium](https://medium.com/geekculture/design-patterns-for-microservices-circuit-breaker-pattern-276249ffab33) |
| 9 | Scale from 0 to Million Users | Scalability | [30 System Design Concepts - AlgoMaster](https://blog.algomaster.io/p/30-system-design-concepts) |
| 10 | Consistent Hashing | Core Concepts | [Consistent Hashing - AlgoMaster](https://algomaster.io/learn/system-design/consistent-hashing) |
| 11 | Design URL Shortener | Practice Problem | [Design URL Shortener like TinyURL - AlgoMaster](https://algomaster.io/learn/system-design-interviews/design-url-shortener) |
| 12 | Back of the Envelope Estimation | Interview Skill | [How to Answer a System Design Interview - AlgoMaster](https://algomaster.io/learn/system-design-interviews/answering-framework) |
| 13 | Design Key-Value Store | Practice Problem | [Design Distributed Key-Value Store - YouTube](https://www.youtube.com/watch?v=rnZmdmlR-2M) |
| 14 | SQL vs NoSQL, When to Use Which DB | Database | [SQL vs NoSQL - AlgoMaster](https://algomaster.io/learn/system-design/sql-vs-nosql) |
| 15 | Design WhatsApp | Practice Problem | [Design WhatsApp - AlgoMaster](https://algomaster.io/learn/system-design-interviews/design-whatsapp) |
| 16 | Design Rate Limiter | Practice Problem | [Rate Limiting Algorithms Explained with Code - AlgoMaster](https://blog.algomaster.io/p/rate-limiting-algorithms-explained-with-code) |
| 17 | Design Search Autocomplete / Typeahead System | Practice Problem | [Design a Search Typeahead System - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/design-a-search-typeahead-system-system-design/) |
| 18 | Message Queues (Kafka, etc.) | Async Communication | [Message Queues - AlgoMaster](https://algomaster.io/learn/system-design/message-queues) |
| 19 | Proxy Servers (Forward vs Reverse Proxy) | Networking | [Proxy vs Reverse Proxy Explained - AlgoMaster](https://blog.algomaster.io/p/proxy-vs-reverse-proxy-explained) |
| 20 | Content Delivery Network (CDN) | Caching | [Content Delivery Network (CDN) - AlgoMaster](https://algomaster.io/learn/system-design/content-delivery-network-cdn) |
| 21 | Storage Types (Block, File, Object/S3, RAID) | Storage | [15 Types of Databases - AlgoMaster](https://blog.algomaster.io/p/15-types-of-databases) |
| 22 | File System (GFS, HDFS) | Storage | [The Google File System - Research Paper](https://static.googleusercontent.com/media/research.google.com/en//archive/gfs-sosp2003.pdf) |
| 23 | Bloom Filter | Core Concepts | [Bloom Filters - AlgoMaster](https://algomaster.io/learn/system-design/bloom-filters) |
| 24 | Merkle Tree, Gossiping Protocol | Distributed Systems | [Gossip Protocol Explained - High Scalability](https://highscalability.com/blog/2023/7/16/gossip-protocol-explained.html) |
| 25 | Caching (Cache Invalidation, Eviction Policies) | Caching | [7 Cache Eviction Strategies - AlgoMaster](https://blog.algomaster.io/p/7-cache-eviction-strategies) |
| 26 | Database Sharding (Horizontal & Vertical) / Partitioning | Database Scaling | [Database Sharding - AlgoMaster](https://algomaster.io/learn/system-design/sharding) |
| 27 | Database Replication, Mirroring | Database Scaling | [What is Data Replication? - Redis](https://redis.com/blog/what-is-data-replication/) |
| 28 | Leader Election | Distributed Systems | [Consensus in Distributed Systems - Medium](https://medium.com/@sourabhatta1819/consensus-in-distributed-system-ac79f8ba2b8c) |
| 29 | Database Indexing | Database | [Database Indexes - AlgoMaster](https://algomaster.io/learn/system-design/indexing) |

## HLD - Design Problems

| # | System | Difficulty | Resource |
|---|---|---|---|
| 1 | Notification System | Medium | [Design Notification Service - AlgoMaster](https://algomaster.io/learn/system-design-interviews/design-notification-service) |
| 2 | Pastebin | Easy | [Design URL Shortener (similar approach) - AlgoMaster](https://algomaster.io/learn/system-design-interviews/design-url-shortener) |
| 3 | Twitter | Medium | [Design Twitter - YouTube](https://www.youtube.com/watch?v=wYk0xPP_P_8) |
| 4 | Dropbox | Hard | [Design File Sharing System like Dropbox - YouTube](https://www.youtube.com/watch?v=U0xTu6E2CT8) |
| 5 | Instagram | Medium | [Design Instagram - AlgoMaster](https://algomaster.io/learn/system-design-interviews/design-instagram) |
| 6 | YouTube | Medium | [Design YouTube - YouTube](https://www.youtube.com/watch?v=jPKTo1iGQiE) |
| 7 | Google Drive | Hard | [Design Distributed Cloud Storage like S3 - YouTube](https://www.youtube.com/watch?v=UmWtcgC96X8) |
| 8 | Web Crawler | Hard | [Design Distributed Web Crawler - YouTube](https://www.youtube.com/watch?v=BKZxZwUgL3Y) |
| 9 | Facebook News Feed / Newsfeed System | Medium | [Design Facebook - YouTube](https://www.youtube.com/watch?v=9-hjBGxuiEs) |
| 10 | Ticket Master | Hard | [Design Ticket Booking System like BookMyShow - YouTube](https://www.youtube.com/watch?v=lBAwJgoO3Ek) |
| 11 | NearByFriends or Yelp | Hard | [Design Location Based Service like Yelp - YouTube](https://www.youtube.com/watch?v=M4lR_Va97cQ) |

## FDE - AI System Design Problems

These are customer-facing AI systems to design, build, evaluate, and operate. Each problem has a folder under [`fde/`](./fde/README.md) with a design prompt, starting resources, and space for architecture, trade-offs, experiments, and interview reflections.

| # | System | Difficulty | Resource |
|---|---|---|---|
| 1 | Enterprise Knowledge Assistant with Permissions | Medium | [OpenAI Retrieval Guide](https://developers.openai.com/api/docs/guides/retrieval) |
| 2 | Customer Support Copilot | Medium | [OpenAI Using Tools Guide](https://developers.openai.com/api/docs/guides/tools) |
| 3 | Document Extraction and Review Pipeline | Medium | [OpenAI Structured Outputs Guide](https://developers.openai.com/api/docs/guides/structured-outputs) |
| 4 | Natural Language Analytics Assistant | Hard | [OpenAI Using Tools Guide](https://developers.openai.com/api/docs/guides/tools) |
| 5 | Tool-Using Operations Agent with Approvals | Hard | [OpenAI Agents SDK Human-in-the-Loop Guide](https://openai.github.io/openai-agents-python/human_in_the_loop/) |
| 6 | Multi-Tenant AI Gateway | Hard | [OpenAI Rate Limits Guide](https://developers.openai.com/api/docs/guides/rate-limits) |
| 7 | AI Evaluation and Monitoring Platform | Hard | [OpenAI Evaluation Best Practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) |
| 8 | Real-Time Voice Support Agent | Hard | [OpenAI Voice Agents Guide](https://developers.openai.com/api/docs/guides/voice-agents) |
| 9 | Codebase Onboarding Assistant | Medium | [OpenAI Retrieval Guide](https://developers.openai.com/api/docs/guides/retrieval) |
| 10 | Batch Data Enrichment Pipeline | Medium | [OpenAI Batch API Guide](https://developers.openai.com/api/docs/guides/batch) |

## How I Track Progress

- **`PROGRESS.md`** — master checklist with status per item.
- **GitHub Issues** — one issue per problem, labeled by track (`lld`/`hld`/`fde`) and status (`todo`/`in-progress`/`done`).
- **Per-problem folders** — notes, design docs, and code under `lld/`, `hld/`, and `fde/`.

### Status legend

- `[ ]` not started  ·  `[~]` in progress  ·  `[x]` done

### Folder layout

```
lld/
  01-solid-principles/
    NOTES.md        # requirements, approach, patterns used
    src/            # Java implementation
hld/
  01-url-shortener/
    NOTES.md        # requirements, estimation, architecture, trade-offs
    diagrams/       # ASCII / image diagrams
fde/
  Enterprise-Knowledge-Assistant-with-Permissions/
    NOTES.md        # customer requirements, AI workflow, evals, operations
```

---

_Original LLD/HLD list generated from `LLD_HLD_Interview_Prep.xlsx`; FDE track curated separately._
