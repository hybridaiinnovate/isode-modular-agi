Installation steps for systemd unit (Linux):

1. Copy service file to /etc/systemd/system:

   sudo cp isode-omega.service /etc/systemd/system/isode-omega.service

2. Create logs directory and adjust permissions:

   sudo mkdir -p /var/log/isode
   sudo chown -R isode:isode /var/log/isode

3. Install application to /opt/isode/app (example):

   sudo mkdir -p /opt/isode/app
   sudo cp -r /path/to/Isode\ Core\ Files/* /opt/isode/app/
   sudo chown -R isode:isode /opt/isode/app

4. Enable and start:

   sudo systemctl daemon-reload
   sudo systemctl enable isode-omega
   sudo systemctl start isode-omega

5. Check logs:

   sudo journalctl -u isode-omega -f
