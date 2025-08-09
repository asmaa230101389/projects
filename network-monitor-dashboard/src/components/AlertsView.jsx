import { useState, useEffect } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Button } from '@/components/ui/button.jsx'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select.jsx'
import { 
  AlertTriangle, Shield, Clock, Globe, 
  RefreshCw, Filter, CheckCircle, XCircle 
} from 'lucide-react'

const AlertsView = () => {
  const [alerts, setAlerts] = useState([])
  const [loading, setLoading] = useState(true)
  const [filters, setFilters] = useState({
    severity: '',
    status: ''
  })
  const [pagination, setPagination] = useState({
    limit: 20,
    offset: 0,
    total_count: 0
  })

  useEffect(() => {
    fetchAlerts()
  }, [filters, pagination.offset])

  const fetchAlerts = async () => {
    setLoading(true)
    try {
      const params = new URLSearchParams({
        limit: pagination.limit,
        offset: pagination.offset,
        ...Object.fromEntries(Object.entries(filters).filter(([_, v]) => v !== ''))
      })

      const response = await fetch(`/api/alerts?${params}`)
      if (response.ok) {
        const data = await response.json()
        setAlerts(data.alerts || [])
        setPagination(prev => ({
          ...prev,
          total_count: data.total_count || 0
        }))
      }
    } catch (error) {
      console.error('Failed to fetch alerts:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleFilterChange = (key, value) => {
    setFilters(prev => ({ ...prev, [key]: value }))
    setPagination(prev => ({ ...prev, offset: 0 }))
  }

  const handlePageChange = (direction) => {
    const newOffset = direction === 'next' 
      ? pagination.offset + pagination.limit
      : Math.max(0, pagination.offset - pagination.limit)
    
    setPagination(prev => ({ ...prev, offset: newOffset }))
  }

  const getSeverityColor = (severity) => {
    const colors = {
      'low': 'bg-green-100 text-green-800 border-green-200',
      'medium': 'bg-yellow-100 text-yellow-800 border-yellow-200',
      'high': 'bg-orange-100 text-orange-800 border-orange-200',
      'critical': 'bg-red-100 text-red-800 border-red-200'
    }
    return colors[severity] || 'bg-gray-100 text-gray-800 border-gray-200'
  }

  const getStatusColor = (status) => {
    const colors = {
      'open': 'bg-red-100 text-red-800',
      'investigating': 'bg-yellow-100 text-yellow-800',
      'resolved': 'bg-green-100 text-green-800',
      'false_positive': 'bg-gray-100 text-gray-800'
    }
    return colors[status] || 'bg-gray-100 text-gray-800'
  }

  const getSeverityIcon = (severity) => {
    switch (severity) {
      case 'critical':
        return <XCircle className="h-5 w-5 text-red-600" />
      case 'high':
        return <AlertTriangle className="h-5 w-5 text-orange-600" />
      case 'medium':
        return <Shield className="h-5 w-5 text-yellow-600" />
      case 'low':
        return <CheckCircle className="h-5 w-5 text-green-600" />
      default:
        return <AlertTriangle className="h-5 w-5 text-gray-600" />
    }
  }

  const formatTimestamp = (timestamp) => {
    return new Date(timestamp).toLocaleString()
  }

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
          <h2 className="text-2xl font-bold">Security Alerts</h2>
          <p className="text-muted-foreground">
            Monitor and manage security alerts and incidents
          </p>
        </div>
        <Button onClick={fetchAlerts} variant="outline" size="sm">
          <RefreshCw className="h-4 w-4 mr-2" />
          Refresh
        </Button>
      </div>

      {/* Filters */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center">
            <Filter className="h-5 w-5 mr-2" />
            Filters
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Severity</label>
              <Select value={filters.severity} onValueChange={(value) => handleFilterChange('severity', value)}>
                <SelectTrigger>
                  <SelectValue placeholder="All severities" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="">All severities</SelectItem>
                  <SelectItem value="low">Low</SelectItem>
                  <SelectItem value="medium">Medium</SelectItem>
                  <SelectItem value="high">High</SelectItem>
                  <SelectItem value="critical">Critical</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium">Status</label>
              <Select value={filters.status} onValueChange={(value) => handleFilterChange('status', value)}>
                <SelectTrigger>
                  <SelectValue placeholder="All statuses" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="">All statuses</SelectItem>
                  <SelectItem value="open">Open</SelectItem>
                  <SelectItem value="investigating">Investigating</SelectItem>
                  <SelectItem value="resolved">Resolved</SelectItem>
                  <SelectItem value="false_positive">False Positive</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Alerts List */}
      <Card>
        <CardHeader>
          <div className="flex justify-between items-center">
            <div>
              <CardTitle>Security Alerts</CardTitle>
              <CardDescription>
                Showing {pagination.offset + 1}-{Math.min(pagination.offset + pagination.limit, pagination.total_count)} of {pagination.total_count} alerts
              </CardDescription>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="space-y-4">
              {[...Array(5)].map((_, i) => (
                <div key={i} className="animate-pulse">
                  <div className="h-24 bg-gray-200 rounded"></div>
                </div>
              ))}
            </div>
          ) : (
            <div className="space-y-4">
              {alerts.map((alert, index) => (
                <div 
                  key={index} 
                  className={`p-6 rounded-lg border-2 transition-all hover:shadow-md ${getSeverityColor(alert.severity)}`}
                >
                  <div className="flex items-start justify-between">
                    <div className="flex items-start space-x-4 flex-1">
                      <div className="mt-1">
                        {getSeverityIcon(alert.severity)}
                      </div>
                      
                      <div className="flex-1 space-y-3">
                        <div className="flex items-center justify-between">
                          <h3 className="text-lg font-semibold">{alert.title}</h3>
                          <div className="flex items-center space-x-2">
                            <Badge className={getStatusColor(alert.status)}>
                              {alert.status.replace('_', ' ')}
                            </Badge>
                            <Badge variant="outline">
                              {alert.severity.toUpperCase()}
                            </Badge>
                          </div>
                        </div>
                        
                        <p className="text-sm text-gray-700">{alert.description}</p>
                        
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                          <div className="space-y-2">
                            <div className="flex items-center space-x-2">
                              <Globe className="h-4 w-4 text-muted-foreground" />
                              <span className="font-medium">Source:</span>
                              <span className="font-mono">{alert.source?.ip}</span>
                              {alert.source?.country && (
                                <span className="text-muted-foreground">({alert.source.country})</span>
                              )}
                            </div>
                            
                            <div className="flex items-center space-x-2">
                              <Shield className="h-4 w-4 text-muted-foreground" />
                              <span className="font-medium">Target:</span>
                              <span className="font-mono">{alert.target?.ip}</span>
                              {alert.target?.hostname && (
                                <span className="text-muted-foreground">({alert.target.hostname})</span>
                              )}
                            </div>
                          </div>
                          
                          <div className="space-y-2">
                            <div className="flex items-center space-x-2">
                              <Clock className="h-4 w-4 text-muted-foreground" />
                              <span className="font-medium">Created:</span>
                              <span>{formatTimestamp(alert.timestamp)}</span>
                            </div>
                            
                            <div className="flex items-center space-x-2">
                              <AlertTriangle className="h-4 w-4 text-muted-foreground" />
                              <span className="font-medium">Category:</span>
                              <span className="capitalize">{alert.category}</span>
                            </div>
                          </div>
                        </div>
                        
                        {alert.evidence && (
                          <div className="mt-4 p-3 bg-white bg-opacity-50 rounded border">
                            <h4 className="font-medium text-sm mb-2">Evidence:</h4>
                            <div className="grid grid-cols-1 md:grid-cols-3 gap-2 text-xs">
                              <div>
                                <span className="font-medium">Event Count:</span> {alert.evidence.event_count}
                              </div>
                              <div>
                                <span className="font-medium">Time Window:</span> {alert.evidence.time_window}
                              </div>
                              {alert.evidence.usernames_attempted && (
                                <div>
                                  <span className="font-medium">Usernames:</span> {alert.evidence.usernames_attempted.slice(0, 3).join(', ')}
                                  {alert.evidence.usernames_attempted.length > 3 && '...'}
                                </div>
                              )}
                            </div>
                          </div>
                        )}
                        
                        {alert.recommended_actions && alert.recommended_actions.length > 0 && (
                          <div className="mt-4">
                            <h4 className="font-medium text-sm mb-2">Recommended Actions:</h4>
                            <ul className="text-xs space-y-1">
                              {alert.recommended_actions.map((action, actionIndex) => (
                                <li key={actionIndex} className="flex items-center space-x-2">
                                  <div className="w-1 h-1 bg-current rounded-full"></div>
                                  <span>{action}</span>
                                </li>
                              ))}
                            </ul>
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}

          {/* Pagination */}
          <div className="flex items-center justify-between mt-6">
            <div className="text-sm text-muted-foreground">
              Page {Math.floor(pagination.offset / pagination.limit) + 1} of {Math.ceil(pagination.total_count / pagination.limit)}
            </div>
            <div className="flex items-center space-x-2">
              <Button
                variant="outline"
                size="sm"
                onClick={() => handlePageChange('prev')}
                disabled={pagination.offset === 0}
              >
                Previous
              </Button>
              <Button
                variant="outline"
                size="sm"
                onClick={() => handlePageChange('next')}
                disabled={pagination.offset + pagination.limit >= pagination.total_count}
              >
                Next
              </Button>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}

export default AlertsView

