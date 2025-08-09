## System Architecture

The network monitoring dashboard follows a modern three-tier architecture:

1.  **Presentation Layer (Frontend)**: Built with React, providing the user interface for real-time data visualization and interaction.
2.  **Application Layer (Backend)**: Developed using Flask, serving as a RESTful API to handle business logic, process log data, perform security analysis, and manage alerts.
3.  **Data Layer**: Utilizes a JSON-based structure for storing system logs and analysis results. For a production environment, this would typically be a robust database like PostgreSQL or MongoDB.

```mermaid
graph TD
    A[User Browser] -->|HTTP/HTTPS| B(Frontend - React)
    B -->|API Calls| C(Backend - Flask API)
    C -->|Data Processing & Analysis| D{Security Analysis Engine}
    C -->|Data Storage/Retrieval| E[Data Layer - JSON/Database]
    D -->|Alerts & Insights| C
```

### Component Breakdown

*   **Frontend (React Application)**:
    *   **Dashboard Components**: Displays key metrics, charts, and recent activities.
    *   **Log Viewer**: Provides a detailed view of system logs with filtering and search capabilities.
    *   **Alerts Manager**: Manages security alerts, allowing users to view details, change status, and assign actions.
    *   **Suspicious Activities**: Presents detected suspicious patterns and their details.
    *   **Routing**: Manages navigation between different sections of the dashboard.

*   **Backend (Flask API)**:
    *   **API Endpoints**: Exposes RESTful endpoints for logs, analysis results, alerts, and configurations.
    *   **Log Ingestion**: Receives and processes incoming log data.
    *   **Data Storage Module**: Interacts with the data layer to store and retrieve information.
    *   **Analysis Orchestrator**: Triggers and manages the security analysis engine.
    *   **Alerting Module**: Generates and manages security alerts based on analysis results.

*   **Security Analysis Engine (Python Module)**:
    *   **Threat Detection Algorithms**: Implements logic for identifying various attack patterns (brute force, port scan, malware, data exfiltration, privilege escalation).
    *   **Risk Assessment**: Calculates risk scores based on detected threats and indicators.
    *   **Threat Intelligence Integration**: Incorporates external threat data (e.g., IP blacklists) for enhanced detection.
    *   **Anomaly Detection**: Identifies deviations from normal network behavior.

*   **Data Layer (JSON/Database)**:
    *   **Log Storage**: Stores raw and processed system logs.
    *   **Alerts Storage**: Stores generated security alerts and their metadata.
    *   **Configuration Storage**: Stores system configurations and user preferences.

### Data Flow

1.  **Log Ingestion**: System logs are collected from various network devices and sent to the Flask Backend.
2.  **Data Processing**: The Backend processes the raw logs, extracts relevant information, and stores them in the Data Layer.
3.  **Real-time Analysis**: The Security Analysis Engine continuously analyzes incoming logs for suspicious activities and threats.
4.  **Alert Generation**: Upon detecting a threat, the Analysis Engine generates a security alert and sends it back to the Backend.
5.  **Data Retrieval**: The Frontend makes API calls to the Backend to retrieve real-time log data, analysis results, and alerts.
6.  **Visualization**: The Frontend renders the data using interactive charts and tables on the dashboard.
7.  **User Interaction**: Users interact with the dashboard to filter logs, manage alerts, and view reports.

