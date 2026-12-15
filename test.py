from getpass import getpass
import paramiko

def smart_decode(data: bytes) -> str:
    # 兼容 WSL 的 UTF-8 输出与 Windows 中文终端的 GBK 输出
    for enc in ("utf-8", "gbk", "utf-16-le"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")

user, host = "Hrrr", "10.87.78.85"
ssh = paramiko.SSHClient()
ssh.load_system_host_keys()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh.connect(host, username=user, password=getpass("SSH 密码："), timeout=10)
_, stdout, stderr = ssh.exec_command("whoami && hostname")

out = smart_decode(stdout.read())
err = smart_decode(stderr.read())

print(f"已登录 {user}@{host}\n远程返回：\n{out}")
if err:
    print(f"错误提示：\n{err}")

ssh.close()