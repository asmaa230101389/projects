from flask import Blueprint, jsonify, request
import json
import os
from src.analysis_engine import SecurityAnalysisEngine

analysis_bp = Blueprint('analysis', __name__)

# Initialize the analysis engine
analysis_engine = SecurityAnalysisEngine()

def load_dummy_data():
    """Load dummy data from JSON files"""
    base_path = os.path.dirname(os.path.dirname(__file__))
    
    # Load logs
    logs_path = os.path.join(base_path, '..', 'dummy_logs.json')
    with open(logs_path, 'r') as f:
        logs = json.load(f)
    
    return logs

@analysis_bp.route('/analysis/real-time', methods=['GET'])
def get_real_time_analysis():
    """Get real-time security analysis of current logs"""
    try:
        logs = load_dummy_data()
        
        # Perform real-time analysis on recent logs (last 100 entries)
        recent_logs = logs[-100:] if len(logs) > 100 else logs
        
        analysis_results = analysis_engine.analyze_logs(recent_logs)
        
        return jsonify({
            'status': 'success',
            'analysis_timestamp': '2024-01-15T12:00:00Z',
            'logs_analyzed': len(recent_logs),
            'results': analysis_results
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/analysis/full', methods=['GET'])
def get_full_analysis():
    """Get comprehensive analysis of all logs"""
    try:
        logs = load_dummy_data()
        
        analysis_results = analysis_engine.analyze_logs(logs)
        
        return jsonify({
            'status': 'success',
            'analysis_timestamp': '2024-01-15T12:00:00Z',
            'logs_analyzed': len(logs),
            'results': analysis_results
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/analysis/threat-intelligence', methods=['GET'])
def get_threat_intelligence():
    """Get threat intelligence summary"""
    try:
        logs = load_dummy_data()
        
        # Calculate threat intelligence metrics
        threat_intel = {
            'total_logs': len(logs),
            'suspicious_logs': len([log for log in logs if log.get('is_suspicious', False)]),
            'unique_source_ips': len(set(log.get('source_ip') for log in logs)),
            'malicious_ips': [],
            'top_threat_sources': [],
            'attack_patterns': {},
            'geographic_distribution': {},
            'time_based_analysis': {}
        }
        
        # Identify malicious IPs based on reputation
        ip_reputation = analysis_engine.ip_reputation
        malicious_ips = []
        ip_activity_count = {}
        
        for log in logs:
            source_ip = log.get('source_ip')
            if source_ip:
                ip_activity_count[source_ip] = ip_activity_count.get(source_ip, 0) + 1
                if source_ip in ip_reputation and ip_reputation[source_ip] == 'malicious':
                    if source_ip not in [ip['ip'] for ip in malicious_ips]:
                        malicious_ips.append({
                            'ip': source_ip,
                            'reputation': 'malicious',
                            'activity_count': ip_activity_count[source_ip],
                            'threat_level': 'high'
                        })
        
        threat_intel['malicious_ips'] = malicious_ips
        
        # Top threat sources
        top_sources = sorted(ip_activity_count.items(), key=lambda x: x[1], reverse=True)[:10]
        threat_intel['top_threat_sources'] = [
            {'ip': ip, 'activity_count': count, 'reputation': ip_reputation.get(ip, 'unknown')}
            for ip, count in top_sources
        ]
        
        # Attack patterns analysis
        event_types = {}
        for log in logs:
            event_type = log.get('event_type', 'unknown')
            event_types[event_type] = event_types.get(event_type, 0) + 1
        
        threat_intel['attack_patterns'] = event_types
        
        return jsonify(threat_intel)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/analysis/risk-assessment', methods=['GET'])
def get_risk_assessment():
    """Get current risk assessment"""
    try:
        logs = load_dummy_data()
        
        # Perform analysis to get risk score
        analysis_results = analysis_engine.analyze_logs(logs)
        
        risk_assessment = {
            'overall_risk_score': analysis_results['risk_score'],
            'risk_level': _get_risk_level(analysis_results['risk_score']),
            'threat_indicators': analysis_results['threat_indicators'],
            'active_threats': len(analysis_results['suspicious_activities']),
            'critical_alerts': len([
                alert for alert in analysis_results['security_alerts'] 
                if alert.get('severity') == 'critical'
            ]),
            'recommendations': analysis_results['recommendations'],
            'risk_factors': _analyze_risk_factors(analysis_results),
            'trend_analysis': _get_risk_trend()
        }
        
        return jsonify(risk_assessment)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/analysis/anomaly-detection', methods=['GET'])
def get_anomaly_detection():
    """Get anomaly detection results"""
    try:
        logs = load_dummy_data()
        
        anomalies = {
            'detected_anomalies': [],
            'anomaly_score': 0.0,
            'baseline_deviation': {},
            'statistical_outliers': [],
            'behavioral_anomalies': []
        }
        
        # Simple anomaly detection based on log patterns
        from collections import Counter
        import statistics
        
        # Analyze log volume patterns
        hourly_counts = Counter()
        for log in logs:
            timestamp = log.get('@timestamp', '')
            if timestamp:
                hour = timestamp[:13]  # Extract hour
                hourly_counts[hour] += 1
        
        if hourly_counts:
            counts = list(hourly_counts.values())
            mean_count = statistics.mean(counts)
            std_dev = statistics.stdev(counts) if len(counts) > 1 else 0
            
            # Detect outliers (more than 2 standard deviations from mean)
            for hour, count in hourly_counts.items():
                if std_dev > 0 and abs(count - mean_count) > 2 * std_dev:
                    anomalies['statistical_outliers'].append({
                        'timestamp': hour,
                        'log_count': count,
                        'expected_range': f"{mean_count - std_dev:.1f} - {mean_count + std_dev:.1f}",
                        'deviation_score': abs(count - mean_count) / std_dev if std_dev > 0 else 0
                    })
        
        # Detect unusual IP behavior
        ip_behavior = Counter()
        for log in logs:
            source_ip = log.get('source_ip')
            if source_ip:
                ip_behavior[source_ip] += 1
        
        if ip_behavior:
            ip_counts = list(ip_behavior.values())
            ip_mean = statistics.mean(ip_counts)
            ip_std = statistics.stdev(ip_counts) if len(ip_counts) > 1 else 0
            
            for ip, count in ip_behavior.items():
                if ip_std > 0 and count > ip_mean + 2 * ip_std:
                    anomalies['behavioral_anomalies'].append({
                        'source_ip': ip,
                        'activity_count': count,
                        'anomaly_type': 'high_activity',
                        'severity': 'medium' if count > ip_mean + 3 * ip_std else 'low'
                    })
        
        # Calculate overall anomaly score
        anomaly_score = len(anomalies['statistical_outliers']) * 0.3 + len(anomalies['behavioral_anomalies']) * 0.5
        anomalies['anomaly_score'] = min(1.0, anomaly_score / 10)  # Normalize to 0-1
        
        return jsonify(anomalies)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/analysis/patterns', methods=['GET'])
def get_attack_patterns():
    """Get detected attack patterns"""
    try:
        logs = load_dummy_data()
        
        patterns = {
            'detected_patterns': [],
            'pattern_frequency': {},
            'temporal_patterns': {},
            'source_patterns': {},
            'target_patterns': {}
        }
        
        # Analyze attack patterns
        attack_sequences = []
        suspicious_logs = [log for log in logs if log.get('is_suspicious', False)]
        
        # Group suspicious activities by source IP
        from collections import defaultdict
        ip_activities = defaultdict(list)
        
        for log in suspicious_logs:
            source_ip = log.get('source_ip')
            if source_ip:
                ip_activities[source_ip].append({
                    'timestamp': log.get('@timestamp'),
                    'event_type': log.get('event_type'),
                    'target_ip': log.get('destination_ip'),
                    'target_port': log.get('destination_port')
                })
        
        # Detect multi-stage attack patterns
        for source_ip, activities in ip_activities.items():
            if len(activities) >= 3:  # Multi-stage attack
                event_sequence = [activity['event_type'] for activity in activities]
                patterns['detected_patterns'].append({
                    'source_ip': source_ip,
                    'pattern_type': 'multi_stage_attack',
                    'sequence': event_sequence,
                    'duration': 'varies',
                    'severity': 'high',
                    'description': f'Multi-stage attack pattern from {source_ip}'
                })
        
        # Pattern frequency analysis
        event_types = [log.get('event_type') for log in suspicious_logs]
        from collections import Counter
        patterns['pattern_frequency'] = dict(Counter(event_types))
        
        return jsonify(patterns)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def _get_risk_level(risk_score: float) -> str:
    """Convert risk score to risk level"""
    if risk_score >= 0.8:
        return 'CRITICAL'
    elif risk_score >= 0.6:
        return 'HIGH'
    elif risk_score >= 0.4:
        return 'MEDIUM'
    elif risk_score >= 0.2:
        return 'LOW'
    else:
        return 'MINIMAL'

def _analyze_risk_factors(analysis_results: dict) -> list:
    """Analyze and return key risk factors"""
    risk_factors = []
    
    # Check for critical activities
    critical_activities = [
        activity for activity in analysis_results['suspicious_activities']
        if activity.get('severity') == 'critical'
    ]
    
    if critical_activities:
        risk_factors.append({
            'factor': 'Critical Security Incidents',
            'impact': 'high',
            'count': len(critical_activities),
            'description': 'Multiple critical security incidents detected'
        })
    
    # Check threat indicators
    threat_indicators = analysis_results.get('threat_indicators', {})
    
    if threat_indicators.get('malicious_ip_count', 0) > 0:
        risk_factors.append({
            'factor': 'Malicious IP Activity',
            'impact': 'high',
            'count': threat_indicators['malicious_ip_count'],
            'description': 'Activity from known malicious IP addresses'
        })
    
    if threat_indicators.get('suspicious_log_ratio', 0) > 0.1:
        risk_factors.append({
            'factor': 'High Suspicious Activity Ratio',
            'impact': 'medium',
            'count': f"{threat_indicators['suspicious_log_ratio']:.1%}",
            'description': 'Unusually high ratio of suspicious log entries'
        })
    
    return risk_factors

def _get_risk_trend() -> dict:
    """Get risk trend analysis (simplified)"""
    return {
        'trend_direction': 'increasing',
        'change_percentage': '+15%',
        'time_period': '24h',
        'trend_factors': [
            'Increased brute force attempts',
            'New malicious IP addresses',
            'Higher alert volume'
        ]
    }

