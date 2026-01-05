import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return


@app.cell
def _():
    import socket
    import time
    import matplotlib.pyplot as plt


    def tcp_ping(host: str, port: int = 443, timeout: float = 1.0) -> float | None:
        start = time.time()
        try:
            with socket.create_connection((host, port), timeout=timeout):
                return (time.time() - start) * 1000
        except OSError:
            return None


    def ping_many(host: str, count: int = 100, interval: float = 0.2):
        results = []
        timestamps = []

        for i in range(1, count + 1):
            delay = tcp_ping(host)

            if delay is None:
                print(f"{i:03d}: timeout")
            else:
                print(f"{i:03d}: {delay:.2f} ms")
                results.append(delay)
                timestamps.append(i)

            time.sleep(interval)

        return timestamps, results


    # Run the pings
    x, y = ping_many("8.8.8.8", count=100)

    # Plot the results
    if y:
        plt.figure()
        plt.plot(x, y, marker="o")
        plt.xlabel("Ping sequence")
        plt.ylabel("Latency (ms)")
        plt.title("TCP Ping Latency over Time")
        plt.grid(True)
        plt.show()
    else:
        print("No successful pings to plot")
    return


@app.cell
def _():
    import socket as netsock
    import time as timemod
    import statistics as stats
    import matplotlib.pyplot as mplot

    HOST = "1.1.1.1"  # Cloudflare DNS
    PORT = 53         # TCP port for DNS
    COUNT = 100
    TIMEOUT = 5.0

    def measure_connection(host: str, port: int):
        timings = {}

        # DNS resolution
        t0 = timemod.perf_counter()
        try:
            addr_info = netsock.getaddrinfo(host, port, netsock.AF_INET, netsock.SOCK_STREAM)
            address = addr_info[0][4]
            timings["dns_ms"] = (timemod.perf_counter() - t0) * 1000
        except OSError:
            return None

        # TCP handshake
        t0 = timemod.perf_counter()
        try:
            sock = netsock.socket(netsock.AF_INET, netsock.SOCK_STREAM)
            sock.settimeout(TIMEOUT)
            sock.connect(address)
            timings["tcp_ms"] = (timemod.perf_counter() - t0) * 1000
        except OSError:
            return None

        sock.close()
        timings["total_ms"] = timings["dns_ms"] + timings["tcp_ms"]
        return timings

    results = []

    print("seq |   dns ms |   tcp ms | total ms")
    print("----+----------+----------+----------")

    for i in range(1, COUNT + 1):
        measurement = measure_connection(HOST, PORT)

        if measurement is None:
            print(f"{i:3d} | timeout")
        else:
            results.append(measurement)
            print(
                f"{i:3d} | "
                f"{measurement['dns_ms']:8.2f} | "
                f"{measurement['tcp_ms']:8.2f} | "
                f"{measurement['total_ms']:8.2f}"
            )

        timemod.sleep(0.2)

    # Stacked bar chart
    if results:
        dns = [r["dns_ms"] for r in results]
        tcp = [r["tcp_ms"] for r in results]
        indices = list(range(1, len(results) + 1))

        mplot.figure(figsize=(12, 6))
        mplot.bar(indices, dns, label="DNS")
        mplot.bar(indices, tcp, bottom=dns, label="TCP handshake")
        mplot.xlabel("Sample")
        mplot.ylabel("Latency (ms)")
        mplot.title("Connection step latency breakdown (stacked)")
        mplot.legend()
        mplot.grid(axis="y")
        mplot.show()

        print("\nSummary (ms)")
        print(f"DNS   avg: {stats.mean(dns):.2f}")
        print(f"TCP   avg: {stats.mean(tcp):.2f}")
    else:
        print("\nNo successful measurements collected")
    return


@app.cell
def _():
    import socket as netsock2

    try:
        sock = netsock2.create_connection(("www.google.com", 443), timeout=5)
        sock.close()
        print("Connection succeeded")
    except Exception as e:
        print("Connection failed:", e)
    return


@app.cell
def _():
    import socket as netsock_safe
    import time as timemod_safe
    import matplotlib.pyplot as mplot_safe
    import statistics as stats_safe

    # --- Configuration ---
    HOST_SAFE = "mail.ru"  # External HTTP server
    PORT_SAFE = 80             # HTTP port
    COUNT_SAFE = 100
    TIMEOUT_SAFE = 5.0

    def measure_http_connection_safe(host: str, port: int):
        timings_safe = {}

        # --- DNS resolution ---
        t0_safe = timemod_safe.perf_counter()
        try:
            addr_info_safe = netsock_safe.getaddrinfo(host, port, netsock_safe.AF_INET, netsock_safe.SOCK_STREAM)
            address_safe = addr_info_safe[0][4]
            timings_safe["dns_ms"] = (timemod_safe.perf_counter() - t0_safe) * 1000
        except OSError:
            return None

        # --- TCP handshake ---
        t0_safe = timemod_safe.perf_counter()
        try:
            sock_safe = netsock_safe.socket(netsock_safe.AF_INET, netsock_safe.SOCK_STREAM)
            sock_safe.settimeout(TIMEOUT_SAFE)
            sock_safe.connect(address_safe)
            timings_safe["tcp_ms"] = (timemod_safe.perf_counter() - t0_safe) * 1000
        except OSError:
            return None

        # --- Time to first byte (TTFB) ---
        t0_safe = timemod_safe.perf_counter()
        try:
            request_safe = f"HEAD / HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
            sock_safe.sendall(request_safe.encode())
            sock_safe.recv(1)  # Wait for first byte
            timings_safe["ttfb_ms"] = (timemod_safe.perf_counter() - t0_safe) * 1000
        except OSError:
            sock_safe.close()
            return None

        sock_safe.close()
        timings_safe["total_ms"] = timings_safe["dns_ms"] + timings_safe["tcp_ms"] + timings_safe["ttfb_ms"]
        return timings_safe

    # --- Run measurements ---
    results_safe = []

    print("seq |   dns ms |   tcp ms | ttfb ms | total ms")
    print("----+----------+----------+---------+----------")

    for i_safe in range(1, COUNT_SAFE + 1):
        measurement_safe = measure_http_connection_safe(HOST_SAFE, PORT_SAFE)

        if measurement_safe is None:
            print(f"{i_safe:3d} | timeout")
        else:
            results_safe.append(measurement_safe)
            print(
                f"{i_safe:3d} | "
                f"{measurement_safe['dns_ms']:8.2f} | "
                f"{measurement_safe['tcp_ms']:8.2f} | "
                f"{measurement_safe['ttfb_ms']:7.2f} | "
                f"{measurement_safe['total_ms']:8.2f}"
            )

        timemod_safe.sleep(0.5)

    # --- Plot stacked bar chart ---
    if results_safe:
        dns_safe = [r["dns_ms"] for r in results_safe]
        tcp_safe = [r["tcp_ms"] for r in results_safe]
        ttfb_safe = [r["ttfb_ms"] for r in results_safe]
        indices_safe = list(range(1, len(results_safe) + 1))

        mplot_safe.figure(figsize=(12, 6))
        mplot_safe.bar(indices_safe, dns_safe, label="DNS")
        mplot_safe.bar(indices_safe, tcp_safe, bottom=dns_safe, label="TCP handshake")
        bottom_cumulative_safe = [d + t for d, t in zip(dns_safe, tcp_safe)]
        mplot_safe.bar(indices_safe, ttfb_safe, bottom=bottom_cumulative_safe, label="TTFB")
        mplot_safe.xlabel("Sample")
        mplot_safe.ylabel("Latency (ms)")
        mplot_safe.title("Connection latency breakdown: DNS → TCP → TTFB (mail.ru)")
        mplot_safe.legend()
        mplot_safe.grid(axis="y")
        mplot_safe.show()

        # --- Summary ---
        print("\nSummary (ms)")
        print(f"DNS          avg: {stats_safe.mean(dns_safe):.2f}")
        print(f"TCP handshake avg: {stats_safe.mean(tcp_safe):.2f}")
        print(f"TTFB         avg: {stats_safe.mean(ttfb_safe):.2f}")
    else:
        print("\nNo successful measurements collected")
    return


if __name__ == "__main__":
    app.run()
