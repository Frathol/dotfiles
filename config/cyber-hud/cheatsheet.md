cat << 'EOF' > ~/.config/cyber-hud/cheatsheet.md

# Format:

# ## SECTION TITLE

# command :: short description

## 01 NAVIGATION, FILES & PERMISSIONS

mv -i file_lama.txt file_baru.txt :: Move or rename safely (-i confirm overwrite)
cp -rp ./src/ ./dst/ :: Copy directory recursively & preserve permissions/timestamps
mkdir -p ~/htb/target-1/{recon,loot,exploits} :: Create nested workspace directories at once
rm -rf ./folder-sampah/ :: Force remove directory recursively (use carefully)
ln -s /path/to/script.sh /usr/local/bin/mytool :: Create symlink (Nginx configs, global scripts)
chmod +x exploit.py && chmod 600 ~/.ssh/id_rsa :: Make script executable; lock SSH private key perms
sudo chown -R frathol:frathol ./project-folder/ :: Change owner:group recursively

## 02 FILE & BINARY DISCOVERY (FIND)

find / -iname "_wordpress_" 2>/dev/null :: Case-insensitive search, hide permission errors
find /var/log -type f -size +50M 2>/dev/null :: Find regular files larger than 50 MB
find /etc /var/www -type f -mtime -1 2>/dev/null :: Files modified in last 24h (-mmin -30 for 30m, DFIR)
find / -perm -4000 -type f 2>/dev/null :: Find SUID binaries (PrivEsc & Linux hardening audit)
find /tmp/logs -name "\*.log" -mtime +30 -exec rm -f {} + :: Find and execute action on files older than 30d

## 03 TEXT SEARCH & SOC LOG ANALYSIS

grep -rin "password" /etc/ /var/www/ 2>/dev/null :: Recursive, ignore-case, with line numbers
grep -Ev "^#|^$" /etc/ssh/sshd_config :: Strip comment lines (#) and empty lines
grep -Ei -C 3 "failed|unauthorized|invalid user" /var/log/auth.log :: Regex match with 3 lines before/after context
grep -Eo "([0-9]{1,3}\.){3}[0-9]{1,3}" access.log :: Extract IPv4 addresses only (-o match only)
tail -f -n 50 /var/log/nginx/access.log :: Stream live log updates (last 50 lines)
less +F /var/log/syslog :: Follow large log file safely without high RAM (Ctrl+C to browse)
awk '{print $1, $9}' access.log :: Extract specific whitespace columns (IP & HTTP status)
cut -d ':' -f 1,7 /etc/passwd :: Split by delimiter ':' and print fields 1 (user) & 7 (shell)
awk '{print $1}' access.log | sort | uniq -c | sort -rn | head -n 10 :: Top 10 source IPs (brute-force / scanner triage)
sed -i 's/10.129.12.10/10.129.233.210/g' notes.md :: Find & replace all occurrences in-place
grep " 404 " access.log | wc -l :: Count matching lines (e.g., total 404 requests)

## 04 NETWORKING, HTTP & PACKET INSPECTION

ip -br -c a && ip route :: Brief colored interfaces (incl. tun0) & routing table
sudo ss -tulpn :: Listening TCP/UDP ports with process name & PID
curl -ILk https://10.129.233.210 :: Fetch response headers only, follow redirects, ignore self-signed SSL
curl -sk -X POST -H "Content-Type: application/json" -d '{"user":"admin"}' https://target/api/login :: Silent POST request with JSON payload
curl -O ftp://10.129.233.210/WordPress_Blog_Setup_Update.txt :: Download file keeping original server filename
dig +short example.com A && dig example.com TXT :: Quick DNS A record & TXT/SPF/DMARC recon
nc -znv 10.129.233.210 21-25 80 443 :: Fast port check & banner probe (zero-I/O)
nc -lvnp 4444 :: Start reverse shell listener on port 4444
sudo tcpdump -i tun0 -n host 10.129.233.210 -w capture.pcap :: Capture raw traffic on interface to PCAP for Wireshark

## 05 PROCESSES, SERVICES & SYSTEM AUDIT

ps auxf | grep -i "python\|nginx\|sh" :: Process tree across all users (spot rogue parent-child processes)
kill -9 12345 && pkill -f "http.server" :: Force kill by PID or matching command pattern
sudo systemctl status sshd :: Check daemon status (swap with start|stop|restart|enable)
systemctl list-units --type=service --state=running :: List all active running systemd services
sudo journalctl -u sshd --since "1 hour ago" :: Inspect systemd service logs by time window (-f to live follow)
df -h && du -sh \* | sort -h :: Check disk usage & sort subfolder sizes in current dir

## 06 ARCHIVES & COMPRESSION

tar -czvf backup-logs.tar.gz /var/log/nginx/ :: Create gzipped tar archive
tar -xzvf backup-logs.tar.gz -C /tmp/hasil/ :: Extract archive into specific target folder
tar -tzvf suspicious.tar.gz :: Inspect archive contents WITHOUT extracting (safe for DFIR)
zip -r laporan.zip ./screenshots/ notes.md :: Zip folder recursively with files
unzip laporan.zip -d ./folder-ekstrak/ :: Unzip archive into target directory

## 07 SSH, FILE TRANSFER & QUICK SERVER

ssh -i id_rsa -L 9000:127.0.0.1:8080 user@10.129.233.210 :: Local port forward (remote :8080 -> local :9000)
scp file.txt user@10.129.233.210:/tmp/ :: Copy single file to remote host (swap args to download)
rsync -avzP ./local-dir/ user@10.129.233.210:/home/user/backup/ :: Sync directory with compression & resume (-n for dry-run)
python3 -m http.server 8000 :: Spin up instant HTTP server for payload/file transfer

## 08 SOC, FORENSICS & SECURITY ENGINEERING

file suspicious_file :: Identify true file type via magic bytes (catch spoofed extensions)
strings -n 8 suspicious_file | less :: Extract readable ASCII strings (min length 8) from binary
sha256sum suspicious_file && md5sum suspicious_file :: Generate file hashes for IOC / VirusTotal checks
echo "aGVsbG8gd29ybGQ=" | base64 -d :: Decode Base64 payload (remove -d to encode with echo -n)
cat alert.json | jq '.' :: Pretty-print JSON logs (Wazuh, Elastic, CloudTrail)
curl -s https://api.example.com/events | jq '.events[] | {ip: .src_ip, status: .code}' :: Filter & reshape specific JSON fields
sudo nmap -sV -sC 10.129.233.210 | tee scan-result.txt :: Display output live while saving evidence to file

## 09 RECON & LINUX PRIVESC ESSENTIALS

sudo nmap -sC -sV -oA recon/initial 10.129.233.210 :: Default scripts, version enum, save all formats (.nmap/.xml/.gnmap)
sudo nmap -p- --min-rate 5000 -Pn 10.129.233.210 :: Fast full 65535 TCP port sweep skipping host discovery
id && groups && sudo -l :: Check current UID/groups & allowed sudo commands (GTFOBins)
getcap -r / 2>/dev/null :: Find binaries with Linux capabilities (e.g., cap_setuid)
cat /etc/crontab && ls -la /etc/cron.\* :: Audit scheduled cron jobs for writable scripts / persistence
EOF
