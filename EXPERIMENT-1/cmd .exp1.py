Microsoft Windows [Version 10.0.26300.10251]
(c) Microsoft Corporation. All rights reserved.

C:\Users\chenn>ipconfig

Windows IP Configuration


Ethernet adapter vEthernet (WSL (Hyper-V firewall)):

   Connection-specific DNS Suffix  . :
   Link-local IPv6 Address . . . . . : fe80::2f59:7bab:b336:61a7%41
   IPv4 Address. . . . . . . . . . . : 192.168.96.1
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Default Gateway . . . . . . . . . :

Wireless LAN adapter Wi-Fi 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Wi-Fi 5:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . :
   Link-local IPv6 Address . . . . . : fe80::da6:d35f:9971:6b07%9
   IPv4 Address. . . . . . . . . . . : 172.19.50.63
   Subnet Mask . . . . . . . . . . . : 255.255.192.0
   Default Gateway . . . . . . . . . : 172.19.0.1

C:\Users\chenn>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . : keshav
   Primary Dns Suffix  . . . . . . . :
   Node Type . . . . . . . . . . . . : Mixed
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No

Ethernet adapter vEthernet (WSL (Hyper-V firewall)):

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Hyper-V Virtual Ethernet Adapter
   Physical Address. . . . . . . . . : 00-15-5D-B2-EC-13
   DHCP Enabled. . . . . . . . . . . : No
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::2f59:7bab:b336:61a7%41(Preferred)
   IPv4 Address. . . . . . . . . . . : 192.168.96.1(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.240.0
   Default Gateway . . . . . . . . . :
   DHCPv6 IAID . . . . . . . . . . . : 687871325
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-2F-AD-FD-B3-00-E0-4D-68-01-00
   NetBIOS over Tcpip. . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek 8852BE-VT Wireless LAN WiFi 6 PCI-E NIC #2
   Physical Address. . . . . . . . . : FE-3D-C6-13-C2-70
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Wi-Fi 5:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek 8852BE-VT Wireless LAN WiFi 6 PCI-E NIC #5
   Physical Address. . . . . . . . . : FA-3D-C6-13-C2-70
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Realtek 8852BE-VT Wireless LAN WiFi 6 PCI-E NIC
   Physical Address. . . . . . . . . : F8-3D-C6-13-C2-70
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::da6:d35f:9971:6b07%9(Preferred)
   IPv4 Address. . . . . . . . . . . : 172.19.50.63(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.192.0
   Lease Obtained. . . . . . . . . . : 30 December 2026 09:41:57
   Lease Expires . . . . . . . . . . : 30 December 2026 11:29:20
   Default Gateway . . . . . . . . . : 172.19.0.1
   DHCP Server . . . . . . . . . . . : 172.19.0.1
   DHCPv6 IAID . . . . . . . . . . . : 116932038
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-2F-AD-FD-B3-00-E0-4D-68-01-00
   DNS Servers . . . . . . . . . . . : 8.8.8.8
   NetBIOS over Tcpip. . . . . . . . : Enabled

C:\Users\chenn>ping 127.0.0.1

Pinging 127.0.0.1 with 32 bytes of data:
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

Ping statistics for 127.0.0.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\Users\chenn>ping 192.168.1.1

Pinging 192.168.1.1 with 32 bytes of data:
Request timed out.
Request timed out.
Request timed out.
Request timed out.

Ping statistics for 192.168.1.1:
    Packets: Sent = 4, Received = 0, Lost = 4 (100% loss),

C:\Users\chenn>ping 8.8.8.8

Pinging 8.8.8.8 with 32 bytes of data:
Reply from 8.8.8.8: bytes=32 time=20ms TTL=116
Reply from 8.8.8.8: bytes=32 time=41ms TTL=116
Reply from 8.8.8.8: bytes=32 time=41ms TTL=116
Reply from 8.8.8.8: bytes=32 time=20ms TTL=116

Ping statistics for 8.8.8.8:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 20ms, Maximum = 41ms, Average = 30ms

C:\Users\chenn>nslookup google.com
Server:  dns.google
Address:  8.8.8.8

Non-authoritative answer:
Name:    google.com
Addresses:  2404:6800:4000:101f::64
          2404:6800:4000:101f::71
          2404:6800:4000:101f::65
          2404:6800:4000:101f::8a
          142.250.207.142


C:\Users\chenn>tracert google.com

Tracing route to google.com [142.250.207.142]
over a maximum of 30 hops:

  1    21 ms     2 ms     2 ms  172.19.0.1
  2    11 ms     7 ms    20 ms  53.235.119.static-hyd.dvpl [119.235.53.129]
  3     *       21 ms     *     static-1.151.194.14-tataidc.co.in [14.194.151.1]
  4    21 ms    18 ms    22 ms  10.129.226.218
  5     *        *        *     Request timed out.
  6    20 ms     *       26 ms  10.129.21.42
  7    21 ms    17 ms    17 ms  72.14.210.20
  8    22 ms    64 ms    33 ms  pnbomb-bb-in-f14.1e100.net [142.250.207.142]

Trace complete.

C:\Users\chenn>getmac

Physical Address    Transport Name
=================== ==========================================================
F8-3D-C6-13-C2-70   \Device\Tcpip_{628C2E2B-B90E-4C12-A19E-C3290A2553C5}

C:\Users\chenn>S