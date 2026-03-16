#!/usr/bin/env python3
"""HTTP proxy server."""
import socket,threading,argparse
def handle(client):
    req=client.recv(8192);
    if not req: client.close();return
    first_line=req.split(b"\r\n")[0].decode()
    method,url,_=first_line.split(" ",2)
    if "://" in url:
        host_path=url.split("://",1)[1];host=host_path.split("/")[0]
        port=80
        if ":" in host: host,port=host.rsplit(":",1);port=int(port)
    else: client.close();return
    try:
        remote=socket.socket();remote.connect((host,port));remote.send(req)
        while True:
            data=remote.recv(8192)
            if not data: break
            client.send(data)
    except: pass
    client.close()
def main():
    p=argparse.ArgumentParser();p.add_argument("-p","--port",type=int,default=8080)
    a=p.parse_args();srv=socket.socket();srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    srv.bind(("127.0.0.1",a.port));srv.listen(50);print(f"Proxy on :{a.port}")
    while True:
        c,_=srv.accept();threading.Thread(target=handle,args=(c,),daemon=True).start()
if __name__=="__main__": main()
