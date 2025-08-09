import json
import random
from datetime import datetime, timedelta
from faker import Faker
import ipaddress

fake = Faker()

class NetworkDataGenerator:
    def __init__(self):
        self.device_types = ['firewall', 'router', 'switch', 'server', 'workstation', 'proxy']
        self.log_levels = ['DEBUG', 'INFO', 'WARN', 'ERROR', 'CRITICAL']
        self.event_types = [
            'network_connection', 'login_attempt', 'file_access', 'dns_query',
            'http_request', 'ssh_connection', 'vpn_connection', 'email_send',
            'database_query', 'system_startup', 'system_shutdown', 'user_logout'
        ]
        self.protocols = ['TCP', 'UDP', 'ICMP', 'HTTP', 'HTTPS', 'SSH', 'FTP', 'SMTP']
        self.suspicious_ips = [
            '203.0.113.45', '198.51.100.123', '192.0.2.88', '203.0.113.200',
            '198.51.100.50', '192.0.2.150'
        ]
        self.internal_ips = [
            '192.168.1.10', '192.168.1.20', '192.168.1.30', '10.0.0.50',
            '10.0.0.100', '172.16.0.10', '172.16.0.20'
        ]
        
    def generate_ip_address(self, internal=True):
        if internal:
            return random.choice(self.internal_ips)
        else:
            return str(fake.ipv4())
    
    def generate_log_entry(self, suspicious=False):
        timestamp = fake.date_time_between(start_date='-7d', end_date='now')
        
        if suspicious:
            source_ip = random.choice(self.suspicious_ips)
            event_type = random.choice(['login_attempt', 'ssh_connection', 'http_request'])
            log_level = random.choice(['WARN', 'ERROR'])
            threat_score = random.uniform(0.6, 1.0)
            is_suspicious = True
        else:
            source_ip = self.generate_ip_address(random.choice([True, False]))
            event_type = random.choice(self.event_types)
            log_level = random.choice(self.log_levels)
            threat_score = random.uniform(0.0, 0.3)
            is_suspicious = False
        
        destination_ip = random.choice(self.internal_ips)
        
        log_entry = {
            "@timestamp": timestamp.isoformat() + "Z",
            "source_ip": source_ip,
            "destination_ip": destination_ip,
            "source_port": random.randint(1024, 65535),
            "destination_port": random.choice([22, 80, 443, 25, 53, 21, 993, 995]),
            "protocol": random.choice(self.protocols),
            "log_level": log_level,
            "event_type": event_type,
            "message": self.generate_message(event_type, suspicious),
            "raw_log": f"{timestamp.strftime('%b %d %H:%M:%S')} {random.choice(['firewall', 'router', 'server'])}: {event_type} {source_ip} -> {destination_ip}",
            "device_name": f"{random.choice(self.device_types)}-{random.randint(1, 10):02d}",
            "device_type": random.choice(self.device_types),
            "bytes_sent": random.randint(64, 65536),
            "bytes_received": random.randint(64, 65536),
            "session_id": f"sess_{fake.uuid4()[:8]}",
            "username": fake.user_name() if random.random() > 0.3 else None,
            "geo_location": {
                "lat": float(fake.latitude()),
                "lon": float(fake.longitude())
            },
            "tags": random.sample(['web_traffic', 'ssl', 'internal', 'external', 'encrypted'], k=random.randint(1, 3)),
            "is_suspicious": is_suspicious,
            "threat_score": round(threat_score, 2)
        }
        
        # Add HTTP-specific fields for web traffic
        if event_type == 'http_request':
            log_entry.update({
                "user_agent": fake.user_agent(),
                "http_status": random.choice([200, 301, 302, 400, 401, 403, 404, 500, 502, 503])
            })
        
        return log_entry
    
    def generate_message(self, event_type, suspicious=False):
        messages = {
            'network_connection': 'Network connection established' if not suspicious else 'Suspicious network connection detected',
            'login_attempt': 'User login successful' if not suspicious else 'Failed login attempt detected',
            'file_access': 'File accessed successfully' if not suspicious else 'Unauthorized file access attempt',
            'dns_query': 'DNS query resolved' if not suspicious else 'Suspicious DNS query to malicious domain',
            'http_request': 'HTTP request processed' if not suspicious else 'Suspicious HTTP request pattern',
            'ssh_connection': 'SSH connection established' if not suspicious else 'Multiple failed SSH attempts',
            'vpn_connection': 'VPN connection established' if not suspicious else 'Suspicious VPN connection',
            'email_send': 'Email sent successfully' if not suspicious else 'Suspicious email activity',
            'database_query': 'Database query executed' if not suspicious else 'Suspicious database query',
            'system_startup': 'System started successfully',
            'system_shutdown': 'System shutdown initiated',
            'user_logout': 'User logged out successfully'
        }
        return messages.get(event_type, 'Unknown event')
    
    def generate_suspicious_activity(self):
        activity_types = [
            'brute_force_attack', 'port_scan', 'ddos_attack', 'malware_detection',
            'data_exfiltration', 'privilege_escalation', 'lateral_movement'
        ]
        
        activity_type = random.choice(activity_types)
        timestamp = fake.date_time_between(start_date='-1d', end_date='now')
        
        activity = {
            "id": f"susp_activity_{fake.uuid4()[:8]}",
            "timestamp": timestamp.isoformat() + "Z",
            "activity_type": activity_type,
            "severity": random.choice(['medium', 'high', 'critical']),
            "confidence": round(random.uniform(0.7, 0.95), 2),
            "description": self.get_activity_description(activity_type),
            "source_ip": random.choice(self.suspicious_ips),
            "target_ip": random.choice(self.internal_ips),
            "target_service": random.choice(['SSH', 'HTTP', 'HTTPS', 'FTP', 'SMTP']),
            "event_count": random.randint(5, 50),
            "time_window": f"{random.randint(1, 30)}m",
            "related_logs": [f"log_id_{i:03d}" for i in range(random.randint(3, 10))],
            "indicators": self.get_activity_indicators(activity_type),
            "mitigation_suggestions": self.get_mitigation_suggestions(activity_type),
            "status": random.choice(['active', 'investigating', 'resolved']),
            "analyst_notes": "",
            "false_positive": False
        }
        
        return activity
    
    def get_activity_description(self, activity_type):
        descriptions = {
            'brute_force_attack': 'Multiple failed login attempts detected from external source',
            'port_scan': 'Systematic scanning of multiple ports detected',
            'ddos_attack': 'Distributed denial of service attack in progress',
            'malware_detection': 'Malicious software activity detected',
            'data_exfiltration': 'Unusual data transfer patterns suggesting data theft',
            'privilege_escalation': 'Attempt to gain elevated system privileges',
            'lateral_movement': 'Suspicious movement between network segments'
        }
        return descriptions.get(activity_type, 'Unknown suspicious activity')
    
    def get_activity_indicators(self, activity_type):
        indicators = {
            'brute_force_attack': {
                "failed_attempts": random.randint(10, 100),
                "unique_usernames": random.randint(5, 20),
                "time_span_seconds": random.randint(300, 3600)
            },
            'port_scan': {
                "ports_scanned": random.randint(50, 1000),
                "scan_rate": f"{random.randint(10, 100)} ports/sec",
                "target_hosts": random.randint(1, 10)
            },
            'ddos_attack': {
                "request_rate": f"{random.randint(1000, 10000)} req/sec",
                "source_ips": random.randint(100, 1000),
                "bandwidth_consumed": f"{random.randint(100, 1000)} Mbps"
            }
        }
        return indicators.get(activity_type, {"unknown_indicator": "N/A"})
    
    def get_mitigation_suggestions(self, activity_type):
        suggestions = {
            'brute_force_attack': [
                "Block source IP",
                "Enable account lockout",
                "Implement rate limiting"
            ],
            'port_scan': [
                "Block scanning IP",
                "Enable port scan detection",
                "Review firewall rules"
            ],
            'ddos_attack': [
                "Enable DDoS protection",
                "Contact ISP for upstream filtering",
                "Scale infrastructure"
            ]
        }
        return suggestions.get(activity_type, ["Investigate further", "Monitor closely"])
    
    def generate_security_alert(self):
        alert_types = [
            'Brute Force Attack Detected',
            'Port Scan Activity',
            'Malware Communication',
            'Data Exfiltration Attempt',
            'Privilege Escalation',
            'Suspicious Login Pattern'
        ]
        
        timestamp = fake.date_time_between(start_date='-1d', end_date='now')
        alert_title = random.choice(alert_types)
        
        alert = {
            "alert_id": f"alert_{fake.uuid4()[:8]}",
            "timestamp": timestamp.isoformat() + "Z",
            "title": alert_title,
            "description": f"{alert_title.lower()} from external source",
            "severity": random.choice(['medium', 'high', 'critical']),
            "category": random.choice(['authentication', 'network', 'malware', 'data_loss']),
            "source": {
                "ip": random.choice(self.suspicious_ips),
                "country": fake.country(),
                "asn": f"AS{random.randint(10000, 99999)}"
            },
            "target": {
                "ip": random.choice(self.internal_ips),
                "hostname": f"{random.choice(['web', 'db', 'mail'])}-server-{random.randint(1, 10):02d}",
                "service": random.choice(['SSH', 'HTTP', 'HTTPS', 'SMTP'])
            },
            "rule_triggered": alert_title.lower().replace(' ', '_'),
            "evidence": {
                "event_count": random.randint(5, 50),
                "time_window": f"{random.randint(1, 60)} minutes",
                "usernames_attempted": [fake.user_name() for _ in range(random.randint(3, 8))]
            },
            "recommended_actions": [
                "Investigate source IP",
                "Check for successful logins",
                "Consider blocking IP"
            ],
            "status": random.choice(['open', 'investigating', 'resolved']),
            "assigned_to": None,
            "created_at": timestamp.isoformat() + "Z",
            "updated_at": timestamp.isoformat() + "Z"
        }
        
        return alert
    
    def generate_dataset(self, num_logs=1000, num_suspicious=100, num_activities=20, num_alerts=15):
        """Generate a complete dataset for the dashboard"""
        
        # Generate normal logs
        normal_logs = [self.generate_log_entry(suspicious=False) for _ in range(num_logs - num_suspicious)]
        
        # Generate suspicious logs
        suspicious_logs = [self.generate_log_entry(suspicious=True) for _ in range(num_suspicious)]
        
        # Combine and sort by timestamp
        all_logs = normal_logs + suspicious_logs
        all_logs.sort(key=lambda x: x['@timestamp'])
        
        # Generate suspicious activities
        activities = [self.generate_suspicious_activity() for _ in range(num_activities)]
        
        # Generate security alerts
        alerts = [self.generate_security_alert() for _ in range(num_alerts)]
        
        return {
            'logs': all_logs,
            'suspicious_activities': activities,
            'security_alerts': alerts
        }

def save_dataset_to_files():
    """Generate and save dataset to JSON files"""
    generator = NetworkDataGenerator()
    dataset = generator.generate_dataset(num_logs=2000, num_suspicious=200, num_activities=50, num_alerts=30)
    
    # Save logs
    with open('/home/ubuntu/network-monitor-backend/dummy_logs.json', 'w') as f:
        json.dump(dataset['logs'], f, indent=2)
    
    # Save suspicious activities
    with open('/home/ubuntu/network-monitor-backend/dummy_activities.json', 'w') as f:
        json.dump(dataset['suspicious_activities'], f, indent=2)
    
    # Save security alerts
    with open('/home/ubuntu/network-monitor-backend/dummy_alerts.json', 'w') as f:
        json.dump(dataset['security_alerts'], f, indent=2)
    
    print(f"Generated dataset:")
    print(f"- {len(dataset['logs'])} log entries")
    print(f"- {len(dataset['suspicious_activities'])} suspicious activities")
    print(f"- {len(dataset['security_alerts'])} security alerts")
    
    return dataset

if __name__ == "__main__":
    save_dataset_to_files()

