from flask import Blueprint, jsonify, request
import json
import os
from datetime import datetime, timedelta
from collections import defaultdict

logs_bp = Blueprint('logs', __name__)

def load_dummy_data():
    """Load dummy data from JSON files"""
    base_path = os.path.dirname(os.path.dirname(__file__))
    
    # Load logs
    logs_path = os.path.join(base_path, '..', 'dummy_logs.json')
    with open(logs_path, 'r') as f:
        logs = json.load(f)
    
    # Load activities
    activities_path = os.path.join(base_path, '..', 'dummy_activities.json')
    with open(activities_path, 'r') as f:
        activities = json.load(f)
    
    # Load alerts
    alerts_path = os.path.join(base_path, '..', 'dummy_alerts.json')
    with open(alerts_path, 'r') as f:
        alerts = json.load(f)
    
    return logs, activities, alerts

@logs_bp.route('/logs', methods=['GET'])
def get_logs():
    """Get system logs with optional filtering"""
    try:
        logs, _, _ = load_dummy_data()
        
        # Get query parameters
        limit = int(request.args.get('limit', 100))
        offset = int(request.args.get('offset', 0))
        log_level = request.args.get('log_level')
        event_type = request.args.get('event_type')
        source_ip = request.args.get('source_ip')
        suspicious_only = request.args.get('suspicious_only', 'false').lower() == 'true'
        
        # Filter logs
        filtered_logs = logs
        
        if log_level:
            filtered_logs = [log for log in filtered_logs if log.get('log_level') == log_level]
        
        if event_type:
            filtered_logs = [log for log in filtered_logs if log.get('event_type') == event_type]
        
        if source_ip:
            filtered_logs = [log for log in filtered_logs if log.get('source_ip') == source_ip]
        
        if suspicious_only:
            filtered_logs = [log for log in filtered_logs if log.get('is_suspicious', False)]
        
        # Sort by timestamp (newest first)
        filtered_logs.sort(key=lambda x: x.get('@timestamp', ''), reverse=True)
        
        # Apply pagination
        total_count = len(filtered_logs)
        paginated_logs = filtered_logs[offset:offset + limit]
        
        return jsonify({
            'logs': paginated_logs,
            'total_count': total_count,
            'limit': limit,
            'offset': offset
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@logs_bp.route('/logs/recent', methods=['GET'])
def get_recent_logs():
    """Get recent logs for real-time display"""
    try:
        logs, _, _ = load_dummy_data()
        
        # Get logs from the last hour
        now = datetime.utcnow()
        one_hour_ago = now - timedelta(hours=1)
        
        recent_logs = []
        for log in logs:
            log_time = datetime.fromisoformat(log['@timestamp'].replace('Z', ''))
            if log_time >= one_hour_ago:
                recent_logs.append(log)
        
        # Sort by timestamp (newest first)
        recent_logs.sort(key=lambda x: x.get('@timestamp', ''), reverse=True)
        
        # Limit to last 50 entries
        recent_logs = recent_logs[:50]
        
        return jsonify({
            'logs': recent_logs,
            'count': len(recent_logs)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@logs_bp.route('/logs/stats', methods=['GET'])
def get_log_stats():
    """Get log statistics for dashboard"""
    try:
        logs, _, _ = load_dummy_data()
        
        # Calculate statistics
        total_logs = len(logs)
        suspicious_logs = len([log for log in logs if log.get('is_suspicious', False)])
        
        # Count by log level
        log_levels = defaultdict(int)
        for log in logs:
            log_levels[log.get('log_level', 'UNKNOWN')] += 1
        
        # Count by event type
        event_types = defaultdict(int)
        for log in logs:
            event_types[log.get('event_type', 'unknown')] += 1
        
        # Count by device type
        device_types = defaultdict(int)
        for log in logs:
            device_types[log.get('device_type', 'unknown')] += 1
        
        # Top source IPs
        source_ips = defaultdict(int)
        for log in logs:
            if log.get('source_ip'):
                source_ips[log['source_ip']] += 1
        
        top_source_ips = sorted(source_ips.items(), key=lambda x: x[1], reverse=True)[:10]
        
        # Logs over time (last 24 hours, grouped by hour)
        now = datetime.utcnow()
        hourly_counts = defaultdict(int)
        
        for log in logs:
            log_time = datetime.fromisoformat(log['@timestamp'].replace('Z', ''))
            if (now - log_time).total_seconds() <= 86400:  # Last 24 hours
                hour_key = log_time.strftime('%Y-%m-%d %H:00')
                hourly_counts[hour_key] += 1
        
        # Convert to sorted list
        hourly_data = []
        for i in range(24):
            hour = now - timedelta(hours=23-i)
            hour_key = hour.strftime('%Y-%m-%d %H:00')
            hourly_data.append({
                'hour': hour_key,
                'count': hourly_counts.get(hour_key, 0)
            })
        
        return jsonify({
            'total_logs': total_logs,
            'suspicious_logs': suspicious_logs,
            'normal_logs': total_logs - suspicious_logs,
            'log_levels': dict(log_levels),
            'event_types': dict(event_types),
            'device_types': dict(device_types),
            'top_source_ips': top_source_ips,
            'hourly_data': hourly_data
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@logs_bp.route('/activities', methods=['GET'])
def get_suspicious_activities():
    """Get suspicious activities"""
    try:
        _, activities, _ = load_dummy_data()
        
        # Get query parameters
        limit = int(request.args.get('limit', 50))
        offset = int(request.args.get('offset', 0))
        severity = request.args.get('severity')
        activity_type = request.args.get('activity_type')
        
        # Filter activities
        filtered_activities = activities
        
        if severity:
            filtered_activities = [act for act in filtered_activities if act.get('severity') == severity]
        
        if activity_type:
            filtered_activities = [act for act in filtered_activities if act.get('activity_type') == activity_type]
        
        # Sort by timestamp (newest first)
        filtered_activities.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
        
        # Apply pagination
        total_count = len(filtered_activities)
        paginated_activities = filtered_activities[offset:offset + limit]
        
        return jsonify({
            'activities': paginated_activities,
            'total_count': total_count,
            'limit': limit,
            'offset': offset
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@logs_bp.route('/alerts', methods=['GET'])
def get_security_alerts():
    """Get security alerts"""
    try:
        _, _, alerts = load_dummy_data()
        
        # Get query parameters
        limit = int(request.args.get('limit', 50))
        offset = int(request.args.get('offset', 0))
        severity = request.args.get('severity')
        status = request.args.get('status')
        
        # Filter alerts
        filtered_alerts = alerts
        
        if severity:
            filtered_alerts = [alert for alert in filtered_alerts if alert.get('severity') == severity]
        
        if status:
            filtered_alerts = [alert for alert in filtered_alerts if alert.get('status') == status]
        
        # Sort by timestamp (newest first)
        filtered_alerts.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
        
        # Apply pagination
        total_count = len(filtered_alerts)
        paginated_alerts = filtered_alerts[offset:offset + limit]
        
        return jsonify({
            'alerts': paginated_alerts,
            'total_count': total_count,
            'limit': limit,
            'offset': offset
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@logs_bp.route('/dashboard/summary', methods=['GET'])
def get_dashboard_summary():
    """Get summary data for dashboard"""
    try:
        logs, activities, alerts = load_dummy_data()
        
        # Calculate summary statistics
        total_logs = len(logs)
        suspicious_logs = len([log for log in logs if log.get('is_suspicious', False)])
        total_activities = len(activities)
        total_alerts = len(alerts)
        
        # Count alerts by severity
        alert_severity_counts = defaultdict(int)
        for alert in alerts:
            alert_severity_counts[alert.get('severity', 'unknown')] += 1
        
        # Count activities by severity
        activity_severity_counts = defaultdict(int)
        for activity in activities:
            activity_severity_counts[activity.get('severity', 'unknown')] += 1
        
        # Recent critical alerts (last 24 hours)
        now = datetime.utcnow()
        recent_critical_alerts = []
        for alert in alerts:
            alert_time = datetime.fromisoformat(alert['timestamp'].replace('Z', ''))
            if (now - alert_time).total_seconds() <= 86400 and alert.get('severity') == 'critical':
                recent_critical_alerts.append(alert)
        
        # Top threat sources
        threat_sources = defaultdict(int)
        for activity in activities:
            if activity.get('source_ip'):
                threat_sources[activity['source_ip']] += 1
        
        top_threat_sources = sorted(threat_sources.items(), key=lambda x: x[1], reverse=True)[:5]
        
        return jsonify({
            'summary': {
                'total_logs': total_logs,
                'suspicious_logs': suspicious_logs,
                'total_activities': total_activities,
                'total_alerts': total_alerts,
                'critical_alerts_24h': len(recent_critical_alerts)
            },
            'alert_severity_distribution': dict(alert_severity_counts),
            'activity_severity_distribution': dict(activity_severity_counts),
            'recent_critical_alerts': recent_critical_alerts[:5],
            'top_threat_sources': top_threat_sources
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

