Microsoft Windows [Version 10.0.26300.10248]
(c) Microsoft Corporation. All rights reserved.

C:\Users\posha>ipconfig

Windows IP Configuration


Wireless LAN adapter Wi-Fi 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :


Wireless LAN adapter Wi-Fi 4:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :


Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . :
   Link-local IPv6 Address . . . . . : fe80::c43a:f128:e80f:cd37%8
   IPv4 Address. . . . . . . . . . . : 10.12.10.239
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Default Gateway . . . . . . . . . : 10.12.0.1


C:\Users\posha>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . : vikki
   Primary DNS Suffix  . . . . . . . :
   Node Type . . . . . . . . . . . . : Mixed
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No


Wireless LAN adapter Wi-Fi 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek 8852BE-VT Wireless LAN WiFi 6 PCI-E NIC #2
   Physical Address. . . . . . . . . : 3A-8D-3D-90-58-8E
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes


Wireless LAN adapter Wi-Fi 4:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek 8852BE-VT Wireless LAN WiFi 6 PCI-E NIC # (cut off in image)
   Physical Address. . . . . . . . . : 3E-8D-3D-90-58-8E
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes


Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek 8852BE-VT Wireless LAN WiFi 6 PCI-E NIC
   Physical Address. . . . . . . . . : 38-8D-3D-90-58-8E
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::c43a:f128:e80f:cd37%8(Preferred)
   IPv4 Address. . . . . . . . . . . : 10.12.10.239(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Lease Obtained. . . . . . . . . . : 15 December 2026 17:00:48
   Lease Expires . . . . . . . . . . : 15 December 2026 23:00:49
   Default Gateway . . . . . . . . . : 10.12.0.1
   DHCP Server . . . . . . . . . . . : 10.12.0.1
   DHCPv6 IAID . . . . . . . . . . . : 104369469
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-31-8C-E4-82-38-8D-3D-90-58-8E
   DNS Servers . . . . . . . . . . . : 119.235.48.3
                                       119.235.48.2
                                       8.8.8.8
   NetBIOS over Tcpip. . . . . . . . : Enabled


C:\Users\posha>ping 127.0.0.1

Pinging 127.0.0.1 with 32 bytes of data:
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

Ping statistics for 127.0.0.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms


C:\Users\posha>ping 192.168.1.1

Pinging 192.168.1.1 with 32 bytes of data:
Request timed out.
Request timed out.
Request timed out.
Request timed out.

Ping statistics for 192.168.1.1:
    Packets: Sent = 4, Received = 0, Lost = 4 (100% loss),


C:\Users\posha>ping 8.8.8.8

Pinging 8.8.8.8 with 32 bytes of data:
Request timed out.
Reply from 8.8.8.8: bytes=32 time=17ms TTL=116
Reply from 8.8.8.8: bytes=32 time=21ms TTL=116
Reply from 8.8.8.8: bytes=32 time=16ms TTL=116

Ping statistics for 8.8.8.8:
    Packets: Sent = 4, Received = 3, Lost = 1 (25% loss),
Approximate round trip times in milli-seconds:
    Minimum = 16ms, Maximum = 21ms, Average = 18ms


C:\Users\posha>nslookup google.com

Server:  ns2.dvpl.in
Address:  119.235.48.3

Non-authoritative answer:
Name:    google.com
Addresses:  2404:6800:4000:101f::71
            2404:6800:4000:101f::8b
            2404:6800:4000:101f::65
            2404:6800:4000:101f::8a
            192.178.174.139
            192.178.174.101
            192.178.174.138
            192.178.174.113
            192.178.174.102
            192.178.174.100


C:\Users\posha>tracert google.com

Tracing route to google.com [192.178.174.139]
over a maximum of 30 hops:

  1     5 ms     2 ms     1 ms  10.12.0.1
  2     5 ms     4 ms     3 ms  53.235.119.static-hyd.dvpl [119.235.53.129]
  3     *        *        *     Request timed out.
  4    15 ms     *       18 ms  129.122.226.218
  5     *        *        *     Request timed out.
  6     *        *        *     Request timed out.
  7    17 ms    17 ms    17 ms  72.14.210.20
  8    20 ms    16 ms    18 ms  lcbmo-in-f139.1e100.net [192.178.174.139]

Trace complete.


C:\Users\posha>getmac

Physical Address      Transport Name
===================   ==============================================================
38-8D-3D-90-58-8E      \Device\Tcpip_{59979285-2197-4392-AF1E-96C3E4A1E186}


C:\Users\posha>