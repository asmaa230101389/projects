import { useState, useEffect } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Progress } from '@/components/ui/progress.jsx'
import { 
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
  LineChart, Line, PieChart, Pie, Cell, Area, AreaChart
} from 'recharts'
import { 
  Shield, AlertTriangle, Activity, TrendingUp, 
  Server, Globe, Clock, Users 
} from 'lucide-react'

const Dashboard = ({ data }) => {
  const [logStats, setLogStats] = useState(null)
  const [recentLogs, setRecentLogs] = useState([])

  useEffect(() => {
    fetchLogStats()
    fetchRecentLogs()
  }, [])

  const fetchLogStats = async () => {
    try {
      const response = await fetch('/api/logs/stats')
      if (response.ok) {
        const stats = await response.json()
        setLogStats(stats)
      }
    } catch (error) {
      console.error('Failed to fetch log stats:', error)
    }
  }

  const fetchRecentLogs = async () => {
    try {
      const response = await fetch('/api/logs/recent')
      if (response.ok) {
        const logs = await response.json()
        setRecentLogs(logs.logs || [])
      }
    } catch (error) {
      console.error('Failed to fetch recent logs:', error)
    }
  }

  if (!data || !logStats) {
    return (
      <div className="p-6">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {[...Array(4)].map((_, i) => (
            <Card key={i} className="animate-pulse">
              <CardHeader className="pb-2">
                <div className="h-4 bg-gray-200 rounded w-3/4"></div>
              </CardHeader>
              <CardContent>
                <div className="h-8 bg-gray-200 rounded w-1/2"></div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    )
  }

  const summaryCards = [
    {
      title: 'Total Logs',
      value: data.summary?.total_logs || 0,
      icon: Activity,
      color: 'text-blue-600',
      bgColor: 'bg-blue-100',
      change: '+12%'
    },
    {
      title: 'Suspicious Activities',
      value: data.summary?.total_activities || 0,
      icon: Shield,
      color: 'text-orange-600',
      bgColor: 'bg-orange-100',
      change: '+5%'
    },
    {
      title: 'Security Alerts',
      value: data.summary?.total_alerts || 0,
      icon: AlertTriangle,
      color: 'text-red-600',
      bgColor: 'bg-red-100',
      change: '+8%'
    },
    {
      title: 'Critical Alerts (24h)',
      value: data.summary?.critical_alerts_24h || 0,
      icon: TrendingUp,
      color: 'text-purple-600',
      bgColor: 'bg-purple-100',
      change: '-2%'
    }
  ]

  // Prepare chart data
  const logLevelData = Object.entries(logStats.log_levels || {}).map(([level, count]) => ({
    level,
    count
  }))

  const eventTypeData = Object.entries(logStats.event_types || {}).slice(0, 8).map(([type, count]) => ({
    type: type.replace('_', ' '),
    count
  }))

  const hourlyData = logStats.hourly_data || []

  const severityColors = {
    low: '#10B981',
    medium: '#F59E0B',
    high: '#EF4444',
    critical: '#7C2D12'
  }

  const alertSeverityData = Object.entries(data.alert_severity_distribution || {}).map(([severity, count]) => ({
    name: severity,
    value: count,
    color: severityColors[severity] || '#6B7280'
  }))

  return (
    <div className="p-6 space-y-6">
      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {summaryCards.map((card, index) => {
          const Icon = card.icon
          return (
            <Card key={index} className="hover:shadow-lg transition-shadow">
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium text-muted-foreground">
                  {card.title}
                </CardTitle>
                <div className={`p-2 rounded-lg ${card.bgColor}`}>
                  <Icon className={`h-4 w-4 ${card.color}`} />
                </div>
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold">{card.value.toLocaleString()}</div>
                <p className="text-xs text-muted-foreground">
                  <span className="text-green-600">{card.change}</span> from last period
                </p>
              </CardContent>
            </Card>
          )
        })}
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Log Activity Over Time */}
        <Card>
          <CardHeader>
            <CardTitle>Log Activity (Last 24 Hours)</CardTitle>
            <CardDescription>Hourly log volume trends</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <AreaChart data={hourlyData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis 
                  dataKey="hour" 
                  tickFormatter={(value) => new Date(value).getHours() + ':00'}
                />
                <YAxis />
                <Tooltip 
                  labelFormatter={(value) => new Date(value).toLocaleString()}
                />
                <Area 
                  type="monotone" 
                  dataKey="count" 
                  stroke="#3B82F6" 
                  fill="#3B82F6" 
                  fillOpacity={0.3}
                />
              </AreaChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Alert Severity Distribution */}
        <Card>
          <CardHeader>
            <CardTitle>Alert Severity Distribution</CardTitle>
            <CardDescription>Breakdown of alerts by severity level</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={alertSeverityData}
                  cx="50%"
                  cy="50%"
                  outerRadius={100}
                  fill="#8884d8"
                  dataKey="value"
                  label={({ name, value }) => `${name}: ${value}`}
                >
                  {alertSeverityData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>

      {/* Additional Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Log Levels Distribution */}
        <Card>
          <CardHeader>
            <CardTitle>Log Levels Distribution</CardTitle>
            <CardDescription>Distribution of log entries by severity level</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={logLevelData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="level" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="count" fill="#10B981" />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Top Event Types */}
        <Card>
          <CardHeader>
            <CardTitle>Top Event Types</CardTitle>
            <CardDescription>Most common types of events in the system</CardDescription>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={eventTypeData} layout="horizontal">
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis type="number" />
                <YAxis dataKey="type" type="category" width={100} />
                <Tooltip />
                <Bar dataKey="count" fill="#F59E0B" />
              </BarChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>

      {/* Recent Activity and Top Threats */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Recent Critical Alerts */}
        <Card>
          <CardHeader>
            <CardTitle>Recent Critical Alerts</CardTitle>
            <CardDescription>Latest high-priority security alerts</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {data.recent_critical_alerts?.length > 0 ? (
                data.recent_critical_alerts.map((alert, index) => (
                  <div key={index} className="flex items-center justify-between p-3 bg-red-50 rounded-lg border border-red-200">
                    <div className="flex items-center space-x-3">
                      <AlertTriangle className="h-5 w-5 text-red-600" />
                      <div>
                        <p className="font-medium text-sm">{alert.title}</p>
                        <p className="text-xs text-muted-foreground">
                          {new Date(alert.timestamp).toLocaleString()}
                        </p>
                      </div>
                    </div>
                    <Badge variant="destructive">{alert.severity}</Badge>
                  </div>
                ))
              ) : (
                <p className="text-muted-foreground text-center py-4">No critical alerts in the last 24 hours</p>
              )}
            </div>
          </CardContent>
        </Card>

        {/* Top Threat Sources */}
        <Card>
          <CardHeader>
            <CardTitle>Top Threat Sources</CardTitle>
            <CardDescription>IP addresses with most suspicious activities</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {data.top_threat_sources?.length > 0 ? (
                data.top_threat_sources.map(([ip, count], index) => (
                  <div key={index} className="flex items-center justify-between">
                    <div className="flex items-center space-x-3">
                      <Globe className="h-4 w-4 text-orange-600" />
                      <span className="font-mono text-sm">{ip}</span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <Progress value={(count / Math.max(...data.top_threat_sources.map(([, c]) => c))) * 100} className="w-20" />
                      <span className="text-sm font-medium">{count}</span>
                    </div>
                  </div>
                ))
              ) : (
                <p className="text-muted-foreground text-center py-4">No threat sources detected</p>
              )}
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Recent Logs */}
      <Card>
        <CardHeader>
          <CardTitle>Recent System Logs</CardTitle>
          <CardDescription>Latest log entries from monitored systems</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-2">
            {recentLogs.slice(0, 10).map((log, index) => (
              <div key={index} className="flex items-center justify-between p-2 hover:bg-gray-50 rounded">
                <div className="flex items-center space-x-3">
                  <Badge variant={log.is_suspicious ? "destructive" : "secondary"}>
                    {log.log_level}
                  </Badge>
                  <span className="text-sm">{log.message}</span>
                </div>
                <div className="flex items-center space-x-2 text-xs text-muted-foreground">
                  <span>{log.source_ip}</span>
                  <Clock className="h-3 w-3" />
                  <span>{new Date(log['@timestamp']).toLocaleTimeString()}</span>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}

export default Dashboard

