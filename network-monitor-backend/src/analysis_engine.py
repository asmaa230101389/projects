import json
import re
from datetime import datetime, timedelta
from collections import defaultdict, Counter
from typing import List, Dict, Any, Tuple
import ipaddress

class SecurityAnalysisEngine:
    """
    Advanced security analysis engine for detecting suspicious activities
    and generating security alerts from network logs.
    """
    
    def __init__(self):
        self.threat_patterns = self._load_threat_patterns()
        self.ip_reputation = self._load_ip_reputation()
        self.baseline_metrics = {}
        
    def _load_threat_patterns(self) -> Dict[str, Any]:
        """Load predefined threat detection patterns"""
        return {
            'brute_force': {
                'failed_login_threshold': 5,
                'time_window_minutes': 5,
                'patterns': [
                    r'failed.*login',
                    r'authentication.*failed',
                    r'invalid.*password',
                    r'login.*denied'
                ]
            },
            'port_scan': {
                'port_threshold': 10,
                'time_window_minutes': 2,
                'patterns': [
                    r'connection.*refused',
                    r'port.*scan',
                    r'syn.*flood'
                ]
            },
            'malware_communication': {
                'suspicious_domains': [
                    'malware.example.com',
                    'c2.badactor.net',
                    'botnet.evil.org'
                ],
                'patterns': [
                    r'malware.*detected',
                    r'virus.*found',
                    r'trojan.*activity'
                ]
            },
            'data_exfiltration': {
                'data_threshold_mb': 100,
                'time_window_minutes': 10,
                'patterns': [
                    r'large.*transfer',
                    r'data.*exfiltration',
                    r'unauthorized.*download'
                ]
            },
            'privilege_escalation': {
                'patterns': [
                    r'privilege.*escalation',
                    r'sudo.*failed',
                    r'unauthorized.*access',
                    r'admin.*attempt'
                ]
            }
        }
    
    def _load_ip_reputation(self) -> Dict[str, str]:
        """Load IP reputation database"""
        return {
            '203.0.113.45': 'malicious',
            '198.51.100.123': 'suspicious',
            '192.0.2.88': 'malicious',
            '203.0.113.200': 'suspicious',
            '198.51.100.50': 'suspicious',
            '192.0.2.150': 'malicious'
        }
    
    def analyze_logs(self, logs: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Perform comprehensive analysis on log data
        """
        analysis_results = {
            'suspicious_activities': [],
            'security_alerts': [],
            'threat_indicators': {},
            'risk_score': 0.0,
            'recommendations': []
        }
        
        # Group logs by time windows for pattern analysis
        time_grouped_logs = self._group_logs_by_time(logs)
        
        # Detect various threat patterns
        analysis_results['suspicious_activities'].extend(
            self._detect_brute_force_attacks(time_grouped_logs)
        )
        analysis_results['suspicious_activities'].extend(
            self._detect_port_scans(time_grouped_logs)
        )
        analysis_results['suspicious_activities'].extend(
            self._detect_malware_communication(logs)
        )
        analysis_results['suspicious_activities'].extend(
            self._detect_data_exfiltration(time_grouped_logs)
        )
        analysis_results['suspicious_activities'].extend(
            self._detect_privilege_escalation(logs)
        )
        
        # Generate security alerts based on suspicious activities
        analysis_results['security_alerts'] = self._generate_security_alerts(
            analysis_results['suspicious_activities']
        )
        
        # Calculate threat indicators
        analysis_results['threat_indicators'] = self._calculate_threat_indicators(logs)
        
        # Calculate overall risk score
        analysis_results['risk_score'] = self._calculate_risk_score(
            analysis_results['suspicious_activities'],
            analysis_results['threat_indicators']
        )
        
        # Generate recommendations
        analysis_results['recommendations'] = self._generate_recommendations(
            analysis_results['suspicious_activities'],
            analysis_results['risk_score']
        )
        
        return analysis_results
    
    def _group_logs_by_time(self, logs: List[Dict[str, Any]], window_minutes: int = 5) -> Dict[str, List[Dict[str, Any]]]:
        """Group logs by time windows for pattern analysis"""
        time_groups = defaultdict(list)
        
        for log in logs:
            timestamp = datetime.fromisoformat(log['@timestamp'].replace('Z', ''))
            # Round down to the nearest window
            window_start = timestamp.replace(
                minute=(timestamp.minute // window_minutes) * window_minutes,
                second=0,
                microsecond=0
            )
            window_key = window_start.isoformat()
            time_groups[window_key].append(log)
        
        return dict(time_groups)
    
    def _detect_brute_force_attacks(self, time_grouped_logs: Dict[str, List[Dict[str, Any]]]) -> List[Dict[str, Any]]:
        """Detect brute force attacks based on failed login patterns"""
        suspicious_activities = []
        patterns = self.threat_patterns['brute_force']['patterns']
        threshold = self.threat_patterns['brute_force']['failed_login_threshold']
        
        for window_time, logs in time_grouped_logs.items():
            # Group by source IP
            ip_failures = defaultdict(list)
            
            for log in logs:
                # Check if log matches brute force patterns
                message = log.get('message', '').lower()
                if any(re.search(pattern, message) for pattern in patterns):
                    ip_failures[log.get('source_ip', 'unknown')].append(log)
            
            # Check for IPs exceeding threshold
            for source_ip, failed_logs in ip_failures.items():
                if len(failed_logs) >= threshold:
                    activity = {
                        'id': f"brute_force_{source_ip}_{window_time}",
                        'timestamp': window_time,
                        'activity_type': 'brute_force_attack',
                        'severity': 'high' if len(failed_logs) > threshold * 2 else 'medium',
                        'confidence': min(0.9, 0.5 + (len(failed_logs) / threshold) * 0.1),
                        'description': f'Brute force attack detected from {source_ip}',
                        'source_ip': source_ip,
                        'target_ip': failed_logs[0].get('destination_ip', 'unknown'),
                        'target_service': self._extract_service(failed_logs[0]),
                        'event_count': len(failed_logs),
                        'time_window': '5m',
                        'indicators': {
                            'failed_attempts': len(failed_logs),
                            'unique_usernames': len(set(log.get('username', 'unknown') for log in failed_logs if log.get('username'))),
                            'time_span_seconds': 300
                        },
                        'mitigation_suggestions': [
                            f'Block source IP {source_ip}',
                            'Enable account lockout policies',
                            'Implement rate limiting',
                            'Review authentication logs'
                        ],
                        'status': 'active',
                        'related_logs': [log.get('id', f"log_{i}") for i, log in enumerate(failed_logs)]
                    }
                    suspicious_activities.append(activity)
        
        return suspicious_activities
    
    def _detect_port_scans(self, time_grouped_logs: Dict[str, List[Dict[str, Any]]]) -> List[Dict[str, Any]]:
        """Detect port scanning activities"""
        suspicious_activities = []
        threshold = self.threat_patterns['port_scan']['port_threshold']
        
        for window_time, logs in time_grouped_logs.items():
            # Group by source IP and count unique destination ports
            ip_ports = defaultdict(set)
            ip_logs = defaultdict(list)
            
            for log in logs:
                source_ip = log.get('source_ip', 'unknown')
                dest_port = log.get('destination_port')
                if dest_port:
                    ip_ports[source_ip].add(dest_port)
                    ip_logs[source_ip].append(log)
            
            # Check for IPs scanning multiple ports
            for source_ip, ports in ip_ports.items():
                if len(ports) >= threshold:
                    activity = {
                        'id': f"port_scan_{source_ip}_{window_time}",
                        'timestamp': window_time,
                        'activity_type': 'port_scan',
                        'severity': 'high' if len(ports) > threshold * 2 else 'medium',
                        'confidence': min(0.95, 0.6 + (len(ports) / threshold) * 0.1),
                        'description': f'Port scan detected from {source_ip}',
                        'source_ip': source_ip,
                        'target_ip': ip_logs[source_ip][0].get('destination_ip', 'multiple'),
                        'target_service': 'multiple',
                        'event_count': len(ip_logs[source_ip]),
                        'time_window': '2m',
                        'indicators': {
                            'ports_scanned': len(ports),
                            'scan_rate': f"{len(ports)/2:.1f} ports/min",
                            'target_hosts': len(set(log.get('destination_ip') for log in ip_logs[source_ip]))
                        },
                        'mitigation_suggestions': [
                            f'Block scanning IP {source_ip}',
                            'Enable port scan detection',
                            'Review firewall rules',
                            'Monitor for follow-up attacks'
                        ],
                        'status': 'active',
                        'related_logs': [log.get('id', f"log_{i}") for i, log in enumerate(ip_logs[source_ip])]
                    }
                    suspicious_activities.append(activity)
        
        return suspicious_activities
    
    def _detect_malware_communication(self, logs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect malware communication patterns"""
        suspicious_activities = []
        patterns = self.threat_patterns['malware_communication']['patterns']
        
        # Group by source IP for analysis
        ip_communications = defaultdict(list)
        
        for log in logs:
            message = log.get('message', '').lower()
            if any(re.search(pattern, message) for pattern in patterns):
                ip_communications[log.get('source_ip', 'unknown')].append(log)
        
        for source_ip, comm_logs in ip_communications.items():
            if len(comm_logs) >= 3:  # Threshold for malware communication
                activity = {
                    'id': f"malware_comm_{source_ip}_{datetime.now().isoformat()}",
                    'timestamp': datetime.now().isoformat(),
                    'activity_type': 'malware_detection',
                    'severity': 'critical',
                    'confidence': 0.85,
                    'description': f'Malware communication detected from {source_ip}',
                    'source_ip': source_ip,
                    'target_ip': comm_logs[0].get('destination_ip', 'external'),
                    'target_service': 'multiple',
                    'event_count': len(comm_logs),
                    'time_window': '1h',
                    'indicators': {
                        'communication_attempts': len(comm_logs),
                        'malware_signatures': len(set(log.get('message', '') for log in comm_logs)),
                        'external_connections': len(set(log.get('destination_ip') for log in comm_logs))
                    },
                    'mitigation_suggestions': [
                        f'Isolate infected host {source_ip}',
                        'Run full antivirus scan',
                        'Block external communications',
                        'Investigate lateral movement'
                    ],
                    'status': 'active',
                    'related_logs': [log.get('id', f"log_{i}") for i, log in enumerate(comm_logs)]
                }
                suspicious_activities.append(activity)
        
        return suspicious_activities
    
    def _detect_data_exfiltration(self, time_grouped_logs: Dict[str, List[Dict[str, Any]]]) -> List[Dict[str, Any]]:
        """Detect potential data exfiltration based on data transfer patterns"""
        suspicious_activities = []
        threshold_mb = self.threat_patterns['data_exfiltration']['data_threshold_mb']
        
        for window_time, logs in time_grouped_logs.items():
            # Group by source IP and calculate data transferred
            ip_transfers = defaultdict(int)
            ip_logs = defaultdict(list)
            
            for log in logs:
                source_ip = log.get('source_ip', 'unknown')
                bytes_sent = log.get('bytes_sent', 0)
                if bytes_sent > 0:
                    ip_transfers[source_ip] += bytes_sent
                    ip_logs[source_ip].append(log)
            
            # Check for large data transfers
            for source_ip, total_bytes in ip_transfers.items():
                total_mb = total_bytes / (1024 * 1024)
                if total_mb >= threshold_mb:
                    activity = {
                        'id': f"data_exfil_{source_ip}_{window_time}",
                        'timestamp': window_time,
                        'activity_type': 'data_exfiltration',
                        'severity': 'critical' if total_mb > threshold_mb * 2 else 'high',
                        'confidence': min(0.9, 0.6 + (total_mb / threshold_mb) * 0.1),
                        'description': f'Potential data exfiltration from {source_ip}',
                        'source_ip': source_ip,
                        'target_ip': 'external',
                        'target_service': 'multiple',
                        'event_count': len(ip_logs[source_ip]),
                        'time_window': '10m',
                        'indicators': {
                            'data_transferred_mb': round(total_mb, 2),
                            'transfer_sessions': len(ip_logs[source_ip]),
                            'external_destinations': len(set(log.get('destination_ip') for log in ip_logs[source_ip]))
                        },
                        'mitigation_suggestions': [
                            f'Investigate data access by {source_ip}',
                            'Review file access logs',
                            'Check for unauthorized data access',
                            'Implement data loss prevention'
                        ],
                        'status': 'active',
                        'related_logs': [log.get('id', f"log_{i}") for i, log in enumerate(ip_logs[source_ip])]
                    }
                    suspicious_activities.append(activity)
        
        return suspicious_activities
    
    def _detect_privilege_escalation(self, logs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect privilege escalation attempts"""
        suspicious_activities = []
        patterns = self.threat_patterns['privilege_escalation']['patterns']
        
        escalation_logs = []
        for log in logs:
            message = log.get('message', '').lower()
            if any(re.search(pattern, message) for pattern in patterns):
                escalation_logs.append(log)
        
        if len(escalation_logs) >= 2:  # Multiple escalation attempts
            # Group by source IP
            ip_escalations = defaultdict(list)
            for log in escalation_logs:
                ip_escalations[log.get('source_ip', 'unknown')].append(log)
            
            for source_ip, esc_logs in ip_escalations.items():
                if len(esc_logs) >= 2:
                    activity = {
                        'id': f"priv_esc_{source_ip}_{datetime.now().isoformat()}",
                        'timestamp': datetime.now().isoformat(),
                        'activity_type': 'privilege_escalation',
                        'severity': 'high',
                        'confidence': 0.8,
                        'description': f'Privilege escalation attempts from {source_ip}',
                        'source_ip': source_ip,
                        'target_ip': esc_logs[0].get('destination_ip', 'local'),
                        'target_service': 'system',
                        'event_count': len(esc_logs),
                        'time_window': '30m',
                        'indicators': {
                            'escalation_attempts': len(esc_logs),
                            'targeted_accounts': len(set(log.get('username') for log in esc_logs if log.get('username'))),
                            'methods_used': len(set(log.get('event_type') for log in esc_logs))
                        },
                        'mitigation_suggestions': [
                            f'Review account privileges for {source_ip}',
                            'Check for unauthorized admin access',
                            'Audit system permissions',
                            'Monitor for lateral movement'
                        ],
                        'status': 'active',
                        'related_logs': [log.get('id', f"log_{i}") for i, log in enumerate(esc_logs)]
                    }
                    suspicious_activities.append(activity)
        
        return suspicious_activities
    
    def _generate_security_alerts(self, suspicious_activities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Generate security alerts based on suspicious activities"""
        alerts = []
        
        for activity in suspicious_activities:
            alert = {
                'alert_id': f"alert_{activity['id']}",
                'timestamp': activity['timestamp'],
                'title': self._generate_alert_title(activity),
                'description': activity['description'],
                'severity': activity['severity'],
                'category': self._map_activity_to_category(activity['activity_type']),
                'source': {
                    'ip': activity['source_ip'],
                    'reputation': self.ip_reputation.get(activity['source_ip'], 'unknown'),
                    'country': 'Unknown'  # Would be enriched with GeoIP data
                },
                'target': {
                    'ip': activity['target_ip'],
                    'service': activity['target_service']
                },
                'rule_triggered': activity['activity_type'],
                'evidence': {
                    'event_count': activity['event_count'],
                    'time_window': activity['time_window'],
                    'confidence': activity['confidence']
                },
                'recommended_actions': activity['mitigation_suggestions'],
                'status': 'open',
                'assigned_to': None,
                'created_at': activity['timestamp'],
                'updated_at': activity['timestamp']
            }
            alerts.append(alert)
        
        return alerts
    
    def _generate_alert_title(self, activity: Dict[str, Any]) -> str:
        """Generate human-readable alert titles"""
        titles = {
            'brute_force_attack': 'Brute Force Attack Detected',
            'port_scan': 'Port Scan Activity Detected',
            'malware_detection': 'Malware Communication Detected',
            'data_exfiltration': 'Data Exfiltration Attempt',
            'privilege_escalation': 'Privilege Escalation Detected'
        }
        return titles.get(activity['activity_type'], 'Security Incident Detected')
    
    def _map_activity_to_category(self, activity_type: str) -> str:
        """Map activity types to security categories"""
        mapping = {
            'brute_force_attack': 'authentication',
            'port_scan': 'network',
            'malware_detection': 'malware',
            'data_exfiltration': 'data_loss',
            'privilege_escalation': 'privilege_abuse'
        }
        return mapping.get(activity_type, 'security')
    
    def _calculate_threat_indicators(self, logs: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate various threat indicators from logs"""
        indicators = {}
        
        # IP reputation analysis
        malicious_ips = set()
        suspicious_ips = set()
        
        for log in logs:
            source_ip = log.get('source_ip')
            if source_ip in self.ip_reputation:
                if self.ip_reputation[source_ip] == 'malicious':
                    malicious_ips.add(source_ip)
                elif self.ip_reputation[source_ip] == 'suspicious':
                    suspicious_ips.add(source_ip)
        
        indicators['malicious_ip_count'] = len(malicious_ips)
        indicators['suspicious_ip_count'] = len(suspicious_ips)
        
        # Event type distribution
        event_types = Counter(log.get('event_type', 'unknown') for log in logs)
        indicators['top_event_types'] = dict(event_types.most_common(5))
        
        # Suspicious log ratio
        suspicious_logs = sum(1 for log in logs if log.get('is_suspicious', False))
        indicators['suspicious_log_ratio'] = suspicious_logs / len(logs) if logs else 0
        
        # Geographic distribution (simplified)
        unique_sources = len(set(log.get('source_ip') for log in logs))
        indicators['unique_source_ips'] = unique_sources
        
        return indicators
    
    def _calculate_risk_score(self, suspicious_activities: List[Dict[str, Any]], threat_indicators: Dict[str, Any]) -> float:
        """Calculate overall risk score based on activities and indicators"""
        base_score = 0.0
        
        # Score based on suspicious activities
        severity_weights = {'low': 0.2, 'medium': 0.5, 'high': 0.8, 'critical': 1.0}
        
        for activity in suspicious_activities:
            severity = activity.get('severity', 'low')
            confidence = activity.get('confidence', 0.5)
            base_score += severity_weights.get(severity, 0.2) * confidence
        
        # Adjust based on threat indicators
        malicious_ip_factor = min(1.0, threat_indicators.get('malicious_ip_count', 0) * 0.3)
        suspicious_ratio_factor = threat_indicators.get('suspicious_log_ratio', 0)
        
        final_score = min(1.0, base_score + malicious_ip_factor + suspicious_ratio_factor)
        
        return round(final_score, 3)
    
    def _generate_recommendations(self, suspicious_activities: List[Dict[str, Any]], risk_score: float) -> List[str]:
        """Generate security recommendations based on analysis"""
        recommendations = []
        
        if risk_score > 0.8:
            recommendations.append("CRITICAL: Immediate security response required")
            recommendations.append("Activate incident response team")
            recommendations.append("Consider network isolation for affected systems")
        elif risk_score > 0.6:
            recommendations.append("HIGH: Enhanced monitoring and investigation needed")
            recommendations.append("Review and update security policies")
        elif risk_score > 0.3:
            recommendations.append("MEDIUM: Monitor closely and review logs")
            recommendations.append("Update threat detection rules")
        else:
            recommendations.append("LOW: Continue normal monitoring")
        
        # Activity-specific recommendations
        activity_types = set(activity['activity_type'] for activity in suspicious_activities)
        
        if 'brute_force_attack' in activity_types:
            recommendations.append("Implement stronger authentication policies")
            recommendations.append("Enable account lockout mechanisms")
        
        if 'port_scan' in activity_types:
            recommendations.append("Review firewall configurations")
            recommendations.append("Implement network segmentation")
        
        if 'malware_detection' in activity_types:
            recommendations.append("Update antivirus signatures")
            recommendations.append("Scan all systems for malware")
        
        return recommendations
    
    def _extract_service(self, log: Dict[str, Any]) -> str:
        """Extract service name from log entry"""
        port = log.get('destination_port')
        if port:
            service_map = {
                22: 'SSH',
                80: 'HTTP',
                443: 'HTTPS',
                25: 'SMTP',
                53: 'DNS',
                21: 'FTP',
                993: 'IMAPS',
                995: 'POP3S'
            }
            return service_map.get(port, f'Port {port}')
        return log.get('event_type', 'unknown').upper()

def analyze_network_logs(logs_file_path: str) -> Dict[str, Any]:
    """
    Main function to analyze network logs and return security analysis results
    """
    # Load logs from file
    with open(logs_file_path, 'r') as f:
        logs = json.load(f)
    
    # Initialize analysis engine
    engine = SecurityAnalysisEngine()
    
    # Perform analysis
    results = engine.analyze_logs(logs)
    
    return results

if __name__ == "__main__":
    # Example usage
    results = analyze_network_logs('/home/ubuntu/network-monitor-backend/dummy_logs.json')
    print(f"Analysis complete. Found {len(results['suspicious_activities'])} suspicious activities.")
    print(f"Risk Score: {results['risk_score']}")
    print(f"Generated {len(results['security_alerts'])} security alerts.")

