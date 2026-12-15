import http.client, secrets, os, signal, json, pathlib, socket, subprocess, sys, tempfile, time
binary = str(pathlib.Path(sys.argv[1]).resolve())
level = int(sys.argv[2]) if len(sys.argv)>2 else 0
proxy = int(sys.argv[3]) if len(sys.argv)>3 else 0
with tempfile.TemporaryDirectory() as tmp, socket.socket() as pool:
    pool.bind(("127.0.0.1", 0))
    pool.listen()
    pool.settimeout(20)
    cfg = {"autosave":False,"watch":True,"donate-level":level,"donate-over-proxy":proxy,"cpu":{"enabled":True,"huge-pages":False},"randomx":{"rdmsr":False,"wrmsr":False},"pools":[{"url":"127.0.0.1:"+str(pool.getsockname()[1]),"user":"fixture","pass":"x","algo":"rx/0","enabled":True,"tls":False}]}
    adapter = len(sys.argv)>4
    if adapter:
        sys.path.insert(0,sys.argv[4])
        from native_miner import collect
        with socket.socket() as probe:
            probe.bind(("127.0.0.1",0))
            port=probe.getsockname()[1]
        token=secrets.token_hex(24)
        cfg["api"]={"worker-id":"hm1-before"}
        cfg["http"]={"enabled":True,"host":"127.0.0.1","port":port,"access-token":token,"restricted":True}
    path=pathlib.Path(tmp)/"config.json"
    path.write_text(json.dumps(cfg))
    trace=pathlib.Path(tmp)/"trace"
    with open(pathlib.Path(tmp)/"miner.log","w") as log:
        proc=subprocess.Popen(["strace","-f","-e","trace=connect,sendto,sendmsg,sendmmsg","-o",str(trace),binary,"-c",str(path)],stdout=log,stderr=log,start_new_session=True)
        try:
            conn,_=pool.accept()
            with conn:
                conn.settimeout(10)
                with conn.makefile("rb") as stream:
                    assert json.loads(stream.readline(65536))["method"] == "login"
                time.sleep(3)
                if adapter:
                    for bad in ("wrong-token",):
                        try: collect(port,bad)
                        except ValueError: pass
                        else: raise AssertionError("invalid token accepted")
                    summary=collect(port,token)
                    assert summary["quality"]=="native-api"
                    assert summary["donate_level"]==0, summary
                    assert summary["accepted"]==0, summary
                    assert summary["activation_authorized"] is False
                    def native_summary():
                        client = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
                        try:
                            client.request("GET", "/2/summary", headers={"Authorization":"Bearer "+token})
                            response = client.getresponse()
                            assert response.status == 200
                            return json.loads(response.read())
                        finally:
                            client.close()
                    before = native_summary()
                    assert before["worker_id"] == "hm1-before"
                    assert "hwloc" in before["features"]
                    children = pathlib.Path(f"/proc/{proc.pid}/task/{proc.pid}/children")
                    pids = children.read_text().split()
                    assert len(pids) == 1, pids
                    pid = int(pids[0])
                    stat = pathlib.Path(f"/proc/{pid}/stat")
                    def start_time():
                        return stat.read_text().rsplit(")", 1)[1].split()[19]
                    started = start_time()
                    cfg["api"]["worker-id"] = "hm1-after"
                    cfg["donate-level"] = 99
                    cfg["donate-over-proxy"] = 2
                    path.write_text(json.dumps(cfg))
                    deadline = time.monotonic() + 15
                    while time.monotonic() < deadline:
                        after = native_summary()
                        if after["worker_id"] == "hm1-after":
                            break
                        time.sleep(0.25)
                    else:
                        raise AssertionError("configuration reload not observed")
                    assert children.read_text().split() == [str(pid)]
                    assert start_time() == started
                    assert after["uptime"] >= before["uptime"]
                    assert "hwloc" in after["features"]
                    try: collect(port,"wrong-token")
                    except ValueError: pass
                    else: raise AssertionError("invalid token accepted after reload")
                    summary = collect(port,token)
                    assert summary["quality"] == "native-api"
                    assert summary["donate_level"] == 0
                    assert summary["accepted"] == 0
                    assert summary["activation_authorized"] is False
                    time.sleep(3)
                    print("HM1_RELOAD_SAME_PROCESS_AI1_ZERO_DONATION=PASS")
                    print("AI1_REAL_MINER_API=PASS")
            assert proc.poll() is None
        finally:
            if proc.poll() is None: os.killpg(proc.pid, signal.SIGTERM)
            try: proc.wait(timeout=10)
            except subprocess.TimeoutExpired: os.killpg(proc.pid, signal.SIGKILL); proc.wait()
            log.flush()
            print((pathlib.Path(tmp)/"miner.log").read_text())
    lines=trace.read_text().splitlines()
    inet=[line for line in lines if "sa_family=AF_INET" in line]
    assert inet, "no observed network activity"
    allowed=[pool.getsockname()[1]] + ([port] if adapter else [])
    assert all("sa_family=AF_INET," in line and 'inet_addr("127.0.0.1")' in line and any("htons("+str(p)+")" in line for p in allowed) for line in inet), inet
    print("ZERO_DONATION_STARTUP_NETWORK=PASS")
