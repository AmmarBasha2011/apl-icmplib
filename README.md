# مكتبة icmplib للغة APL

مكتبة icmplib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `icmplib`.

## التثبيت

```
عمار مكتبة تحميل icmplib
```

أو من داخل مشروعك:

```apl
استورد icmplib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `icmplib`، فلازم تكون متسطبة:

```
pip install icmplib
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 37، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكمبليب_سوكيتس_ICMP_سوكيت` | `icmplib.sockets.ICMPSocket` | دالة |
| `يكمبليب_سوكيتس_ICMP_سوكيت_أغلق` | `icmplib.sockets.ICMPSocket.close` | دالة |
| `يكمبليب_سوكيتس_ICMP_سوكيت_ريسيف` | `icmplib.sockets.ICMPSocket.receive` | دالة |
| `يكمبليب_سوكيتس_ICMP_سوكيت_سيند` | `icmplib.sockets.ICMPSocket.send` | دالة |
| `يكمبليب_سوكيتس_ICM_بف_4_سوكيت` | `icmplib.sockets.ICMPv4Socket` | دالة |
| `يكمبليب_سوكيتس_ICM_بف_6_سوكيت` | `icmplib.sockets.ICMPv6Socket` | دالة |
| `يكمبليب_سوكيتس_اسينك_سوكيت` | `icmplib.sockets.AsyncSocket` | دالة |
| `يكمبليب_سوكيتس_اسينك_سوكيت_أغلق` | `icmplib.sockets.AsyncSocket.close` | دالة |
| `يكمبليب_سوكيتس_اسينك_سوكيت_ديتاتش` | `icmplib.sockets.AsyncSocket.detach` | دالة |
| `يكمبليب_سوكيتس_اسينك_سوكيت_ريسيف` | `icmplib.sockets.AsyncSocket.receive` | دالة |
| `يكمبليب_موديلس_ICMP_ريبلي` | `icmplib.models.ICMPReply` | دالة |
| `يكمبليب_موديلس_ICMP_ريبلي_ريس_فور_ستاتوس` | `icmplib.models.ICMPReply.raise_for_status` | دالة |
| `يكمبليب_موديلس_ICMP_ريكويست` | `icmplib.models.ICMPRequest` | دالة |
| `يكمبليب_موديلس_هوب` | `icmplib.models.Hop` | دالة |
| `يكمبليب_موديلس_هوست` | `icmplib.models.Host` | دالة |
| `يكمبليب_وتيلس_اسينك_ريسولف` | `icmplib.utils.async_resolve` | دالة |
| `يكمبليب_وتيلس_ريسولف` | `icmplib.utils.resolve` | دالة |
| `يكمبليب_وتيلس_عشوائي_بيت_ميساج` | `icmplib.utils.random_byte_message` | دالة |
| `يكمبليب_وتيلس_فريد_يدينتيفير` | `icmplib.utils.unique_identifier` | دالة |
| `يكمبليب_وتيلس_هل_هوستنام` | `icmplib.utils.is_hostname` | دالة |
| `يكمبليب_وتيلس_هل_يبف_4_ادريس` | `icmplib.utils.is_ipv4_address` | دالة |
| `يكمبليب_وتيلس_هل_يبف_6_ادريس` | `icmplib.utils.is_ipv6_address` | دالة |
| `يكمبليب_يكسيبتيونس_ICMP_خطأ` | `icmplib.exceptions.ICMPError` | دالة |
| `يكمبليب_يكسيبتيونس_ICMP_سوكيت_خطأ` | `icmplib.exceptions.ICMPSocketError` | دالة |
| `يكمبليب_يكسيبتيونس_ICMP_ليب_خطأ` | `icmplib.exceptions.ICMPLibError` | دالة |
| `يكمبليب_يكسيبتيونس_ICM_بف_4_ديستيناتيون_ونريتشابل` | `icmplib.exceptions.ICMPv4DestinationUnreachable` | دالة |
| `يكمبليب_يكسيبتيونس_ICM_بف_4_وقت_يكسيديد` | `icmplib.exceptions.ICMPv4TimeExceeded` | دالة |
| `يكمبليب_يكسيبتيونس_ICM_بف_6_ديستيناتيون_ونريتشابل` | `icmplib.exceptions.ICMPv6DestinationUnreachable` | دالة |
| `يكمبليب_يكسيبتيونس_ICM_بف_6_وقت_يكسيديد` | `icmplib.exceptions.ICMPv6TimeExceeded` | دالة |
| `يكمبليب_يكسيبتيونس_اسم_لوكوب_خطأ` | `icmplib.exceptions.NameLookupError` | دالة |
| `يكمبليب_يكسيبتيونس_ديستيناتيون_ونريتشابل` | `icmplib.exceptions.DestinationUnreachable` | دالة |
| `يكمبليب_يكسيبتيونس_سوكيت_ادريس_خطأ` | `icmplib.exceptions.SocketAddressError` | دالة |
| `يكمبليب_يكسيبتيونس_سوكيت_برودكاست_خطأ` | `icmplib.exceptions.SocketBroadcastError` | دالة |
| `يكمبليب_يكسيبتيونس_سوكيت_بيرميسيون_خطأ` | `icmplib.exceptions.SocketPermissionError` | دالة |
| `يكمبليب_يكسيبتيونس_سوكيت_ونافيلابل_خطأ` | `icmplib.exceptions.SocketUnavailableError` | دالة |
| `يكمبليب_يكسيبتيونس_مهلة_يكسيديد` | `icmplib.exceptions.TimeoutExceeded` | دالة |
| `يكمبليب_يكسيبتيونس_وقت_يكسيديد` | `icmplib.exceptions.TimeExceeded` | دالة |
| `يكمبليب_PID` | `icmplib.PID` | ثابت |
| `يكمبليب_سوكيتس_بلاتفورم_LINUX` | `icmplib.sockets.PLATFORM_LINUX` | ثابت |
| `يكمبليب_سوكيتس_بلاتفورم_MACOS` | `icmplib.sockets.PLATFORM_MACOS` | ثابت |
| `يكمبليب_سوكيتس_بلاتفورم_نوافذ` | `icmplib.sockets.PLATFORM_WINDOWS` | ثابت |
| `يكمبليب_وتيلس_PID` | `icmplib.utils.PID` | ثابت |
| `يكمبليب_وتيلس_بلاتفورم_LINUX` | `icmplib.utils.PLATFORM_LINUX` | ثابت |
| `يكمبليب_وتيلس_بلاتفورم_MACOS` | `icmplib.utils.PLATFORM_MACOS` | ثابت |
| `يكمبليب_وتيلس_بلاتفورم_نوافذ` | `icmplib.utils.PLATFORM_WINDOWS` | ثابت |
