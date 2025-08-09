# Network Security Monitoring Dashboard

A comprehensive network security monitoring dashboard with real-time log analysis, suspicious activity detection, security alerts, and data visualization capabilities.

## 🚀 Live Demo

**Deployed Application:** [https://19hninc85vjk.manus.space](https://19hninc85vjk.manus.space)

## 📋 Features

### 🔍 Real-time Security Monitoring
- **Live Dashboard**: Real-time metrics and KPI monitoring
- **Log Analysis**: Continuous processing and analysis of system logs
- **Threat Detection**: Advanced algorithms for detecting security threats
- **Risk Assessment**: Dynamic risk scoring and assessment

### 🛡️ Security Detection Capabilities
- **Brute Force Attacks**: Detection of authentication-based attacks
- **Port Scanning**: Identification of network reconnaissance activities
- **Malware Communication**: Detection of malicious network communications
- **Data Exfiltration**: Monitoring for unauthorized data transfers
- **Privilege Escalation**: Detection of unauthorized privilege attempts

### 📊 Data Visualization
- **Interactive Charts**: Real-time charts and graphs using Recharts
- **Alert Distribution**: Visual breakdown of security alerts by severity
- **Trend Analysis**: Historical trend analysis and pattern recognition
- **Geographic Mapping**: Threat source geographic distribution
- **Custom Dashboards**: Configurable dashboard layouts

### 🚨 Alert Management
- **Automated Alerts**: Intelligent alert generation based on threat detection
- **Severity Classification**: Multi-level severity classification (Critical, High, Medium, Low)
- **Alert Correlation**: Advanced correlation of related security events
- **Notification System**: Configurable notification and escalation procedures

## 🏗️ Architecture

### Technology Stack

**Frontend:**
- React 18.x with modern hooks and functional components
- Tailwind CSS for responsive and modern styling
- Recharts for interactive data visualization
- Lucide React for consistent iconography
- Vite for fast development and optimized builds

**Backend:**
- Flask (Python) REST API with comprehensive endpoints
- SQLAlchemy for database operations and ORM
- Flask-CORS for cross-origin resource sharing
- Advanced security analysis engine with threat detection algorithms

**Deployment:**
- Manus Cloud Platform for production hosting
- Docker-ready containerization support
- CI/CD pipeline integration capabilities

### System Components

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend API   │    │  Analysis       │
│   (React)       │◄──►│   (Flask)       │◄──►│  Engine         │
│                 │    │                 │    │  (Python)       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User          │    │   Database      │    │  Threat         │
│   Interface     │    │   (SQLite)      │    │  Intelligence   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 20.x+
- npm or pnpm
- Git

### Local Development Setup

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd network-security-monitor
   ```

2. **Backend Setup**
   ```bash
   cd network-monitor-backend
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   python src/main.py
   ```

3. **Frontend Setup**
   ```bash
   cd network-monitor-dashboard
   npm install
   npm run dev
   ```

4. **Access the Application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:5000

### Production Deployment

1. **Build Frontend**
   ```bash
   cd network-monitor-dashboard
   npm run build
   cp -r dist/* ../network-monitor-backend/src/static/
   ```

2. **Deploy Backend**
   ```bash
   cd network-monitor-backend
   # Deploy using your preferred method (Docker, cloud platform, etc.)
   ```

## 📖 API Documentation

### Base URL
```
Production: https://19hninc85vjk.manus.space/api
Development: http://localhost:5000/api
```

### Key Endpoints

#### Log Management
- `GET /api/logs` - Retrieve system logs
- `GET /api/logs/recent` - Get recent log entries
- `GET /api/logs/stats` - Log statistics and metrics

#### Security Analysis
- `GET /api/analysis/real-time` - Real-time security analysis
- `GET /api/analysis/threat-intelligence` - Threat intelligence summary
- `GET /api/analysis/risk-assessment` - Current risk assessment
- `GET /api/analysis/anomaly-detection` - Anomaly detection results

#### Alert Management
- `GET /api/alerts` - Security alerts
- `GET /api/alerts/critical` - Critical alerts only
- `POST /api/alerts/{id}/status` - Update alert status

### Example API Response
```json
{
  "status": "success",
  "analysis_timestamp": "2024-01-15T12:00:00Z",
  "results": {
    "risk_score": 0.75,
    "suspicious_activities": [...],
    "security_alerts": [...],
    "threat_indicators": {...},
    "recommendations": [...]
  }
}
```

## 🔧 Configuration

### Environment Variables
```bash
# Backend Configuration
FLASK_APP=src/main.py
FLASK_ENV=development
DATABASE_URL=sqlite:///app.db

# Security Configuration
SECRET_KEY=your-secret-key
THREAT_INTEL_API_KEY=your-api-key

# Frontend Configuration
VITE_API_BASE_URL=http://localhost:5000/api
VITE_REFRESH_INTERVAL=30000
```

### Customization Options
- **Alert Thresholds**: Configurable detection sensitivity
- **Dashboard Layout**: Customizable widget arrangements
- **Notification Settings**: Email, webhook, and SMS notifications
- **Data Retention**: Configurable log retention policies

## 🛡️ Security Features

### Threat Detection Algorithms
- **Pattern Matching**: Advanced regex and signature-based detection
- **Statistical Analysis**: Anomaly detection using statistical methods
- **Behavioral Analysis**: User and entity behavior analytics (UEBA)
- **Threat Intelligence**: Integration with external threat feeds

### Security Measures
- **Data Encryption**: Encryption in transit and at rest
- **Access Control**: Role-based access control (RBAC)
- **Audit Logging**: Comprehensive audit trails
- **Input Validation**: Protection against injection attacks

## 📊 Dashboard Features

### Main Dashboard
- **KPI Metrics**: Total logs, suspicious activities, alerts, critical incidents
- **Real-time Charts**: Log activity trends and patterns
- **Alert Distribution**: Severity-based alert breakdown
- **Threat Intelligence**: Top threat sources and indicators

### System Logs View
- **Real-time Log Streaming**: Live log entry display
- **Advanced Filtering**: Multi-criteria filtering and search
- **Export Capabilities**: Data export in multiple formats
- **Log Analysis**: Pattern recognition and correlation

### Security Alerts
- **Alert Management**: Status tracking and assignment
- **Severity Classification**: Critical, High, Medium, Low levels
- **Evidence Collection**: Supporting evidence and context
- **Response Actions**: Recommended mitigation steps

### Suspicious Activities
- **Activity Tracking**: Detailed suspicious activity monitoring
- **Confidence Scoring**: AI-based confidence assessment
- **Investigation Tools**: Deep-dive analysis capabilities
- **Correlation Analysis**: Related activity identification

## 🔍 Monitoring Capabilities

### Real-time Monitoring
- **Live Data Streams**: Continuous data processing
- **Automatic Refresh**: Configurable refresh intervals
- **Push Notifications**: Browser and system notifications
- **Mobile Responsive**: Optimized for mobile devices

### Historical Analysis
- **Trend Analysis**: Long-term pattern identification
- **Comparative Analysis**: Period-over-period comparisons
- **Baseline Establishment**: Normal behavior profiling
- **Predictive Analytics**: Future threat prediction

## 🚨 Alert System

### Alert Types
- **Security Incidents**: Confirmed security threats
- **Anomaly Alerts**: Statistical anomalies and outliers
- **Threshold Alerts**: Metric-based threshold violations
- **Correlation Alerts**: Multi-event correlation results

### Alert Management
- **Status Tracking**: Open, investigating, resolved states
- **Assignment**: Alert assignment to security analysts
- **Escalation**: Automatic escalation procedures
- **Documentation**: Incident documentation and notes

## 📈 Performance Metrics

### System Performance
- **Response Times**: API endpoint performance monitoring
- **Throughput**: Log processing capacity and rates
- **Resource Utilization**: CPU, memory, and storage usage
- **Availability**: System uptime and reliability metrics

### Security Metrics
- **Detection Rate**: Threat detection effectiveness
- **False Positive Rate**: Alert accuracy measurements
- **Mean Time to Detection (MTTD)**: Threat detection speed
- **Mean Time to Response (MTTR)**: Incident response time

## 🔧 Troubleshooting

### Common Issues
1. **Dashboard Not Loading**: Check API connectivity and CORS configuration
2. **Missing Data**: Verify log data sources and API endpoints
3. **Performance Issues**: Review system resources and optimization settings
4. **Alert Issues**: Check alert configuration and threshold settings

### Debug Mode
```bash
# Enable debug logging
export FLASK_ENV=development
export FLASK_DEBUG=1

# Frontend debug mode
npm run dev -- --debug
```

## 🤝 Contributing

We welcome contributions to improve the Network Security Monitoring Dashboard!

### Development Guidelines
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

### Code Standards
- Follow PEP 8 for Python code
- Use ESLint and Prettier for JavaScript/React code
- Write comprehensive tests
- Update documentation for new features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Documentation
- [Complete Project Documentation](project_documentation.md)
- [API Reference](api-docs.md)
- [Deployment Guide](deployment-guide.md)

### Community
- **Issues**: Report bugs and request features via GitHub Issues
- **Discussions**: Join community discussions and Q&A
- **Wiki**: Access additional documentation and tutorials

### Professional Support
For enterprise support, custom development, and consulting services, please contact our team.

---

## 🏆 Acknowledgments

- **React Team**: For the excellent React framework
- **Flask Community**: For the lightweight and powerful Flask framework
- **Recharts**: For beautiful and responsive charting components
- **Tailwind CSS**: For the utility-first CSS framework
- **Manus Platform**: For reliable cloud hosting and deployment

---

**Built with ❤️ for cybersecurity professionals worldwide**

*Last updated: January 2024*

