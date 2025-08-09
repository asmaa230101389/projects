import { useState, useEffect } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Button } from '@/components/ui/button.jsx'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select.jsx'
import { Progress } from '@/components/ui/progress.jsx'
import { 
  Shield, AlertTriangle, Clock, Globe, 
  RefreshCw, Filter, Target, Activity,
  TrendingUp, Eye, CheckCircle
} from 'lucide-react'

const ActivitiesView = () => {
  const [activities, setActivities] = useState([])
  const [loading, setLoading] = useState(true)
  const [filters, setFilters] = useState({
    severity: '',
    activity_type: ''
  })
  const [pagination, setPagination] = useState({
    limit: 15,
    offset: 0,
    total_count: 0
  })

  useEffect(() => {
    fetchActivities()
  }, [filters, pagination.offset])

  const fetchActivities = async () => {
    setLoading(true)
    try {
      const params = new URLSearchParams({
        limit: pagination.limit,
        offset: pagination.offset,
        ...Object.fromEntries(Object.entries(filters).filter(([_, v]) => v !== ''))
      })

      const response = await fetch(`/api/activities?${params}`)
      if (response.ok) {
        const data = await response.json()
        setActivities(data.activities || [])
        setPagination(prev => ({
          ...prev,
          total_count: data.total_count || 0
        }))
      }
    } catch (error) {
      console.error('Failed to fetch activities:', error)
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
      'active': 'bg-red-100 text-red-800',
      'investigating': 'bg-yellow-100 text-yellow-800',
      'resolved': 'bg-green-100 text-green-800'
    }
    return colors[status] || 'bg-gray-100 text-gray-800'
  }

  const getActivityIcon = (activityType) => {
    const icons = {
      'brute_force_attack': <Shield className="h-5 w-5 text-red-600" />,
      'port_scan': <Target className="h-5 w-5 text-orange-600" />,
      'ddos_attack': <TrendingUp className="h-5 w-5 text-red-600" />,
      'malware_detection': <AlertTriangle className="h-5 w-5 text-purple-600" />,
      'data_exfiltration': <Activity className="h-5 w-5 text-red-600" />,
      'privilege_escalation': <Eye className="h-5 w-5 text-orange-600" />,
      'lateral_movement': <Globe className="h-5 w-5 text-yellow-600" />
    }
    return icons[activityType] || <AlertTriangle className="h-5 w-5 text-gray-600" />
  }

  const formatTimestamp = (timestamp) => {
    return new Date(timestamp).toLocaleString()
  }

  const formatActivityType = (type) => {
    return type.split('_').map(word => 
      word.charAt(0).toUpperCase() + word.slice(1)
    ).join(' ')
  }

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
          <h2 className="text-2xl font-bold">Suspicious Activities</h2>
          <p className="text-muted-foreground">
            Monitor and investigate detected suspicious activities and threats
          </p>
        </div>
        <Button onClick={fetchActivities} variant="outline" size="sm">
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
              <label className="text-sm font-medium">Activity Type</label>
              <Select value={filters.activity_type} onValueChange={(value) => handleFilterChange('activity_type', value)}>
                <SelectTrigger>
                  <SelectValue placeholder="All types" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="">All types</SelectItem>
                  <SelectItem value="brute_force_attack">Brute Force Attack</SelectItem>
                  <SelectItem value="port_scan">Port Scan</SelectItem>
                  <SelectItem value="ddos_attack">DDoS Attack</SelectItem>
                  <SelectItem value="malware_detection">Malware Detection</SelectItem>
                  <SelectItem value="data_exfiltration">Data Exfiltration</SelectItem>
                  <SelectItem value="privilege_escalation">Privilege Escalation</SelectItem>
                  <SelectItem value="lateral_movement">Lateral Movement</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Activities List */}
      <Card>
        <CardHeader>
          <div className="flex justify-between items-center">
            <div>
              <CardTitle>Suspicious Activities</CardTitle>
              <CardDescription>
                Showing {pagination.offset + 1}-{Math.min(pagination.offset + pagination.limit, pagination.total_count)} of {pagination.total_count} activities
              </CardDescription>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="space-y-4">
              {[...Array(5)].map((_, i) => (
                <div key={i} className="animate-pulse">
                  <div className="h-32 bg-gray-200 rounded"></div>
                </div>
              ))}
            </div>
          ) : (
            <div className="space-y-6">
              {activities.map((activity, index) => (
                <div 
                  key={index} 
                  className={`p-6 rounded-lg border-2 transition-all hover:shadow-md ${getSeverityColor(activity.severity)}`}
                >
                  <div className="flex items-start justify-between mb-4">
                    <div className="flex items-start space-x-4">
                      <div className="mt-1">
                        {getActivityIcon(activity.activity_type)}
                      </div>
                      
                      <div className="flex-1">
                        <div className="flex items-center justify-between mb-2">
                          <h3 className="text-lg font-semibold">
                            {formatActivityType(activity.activity_type)}
                          </h3>
                          <div className="flex items-center space-x-2">
                            <Badge className={getStatusColor(activity.status)}>
                              {activity.status}
                            </Badge>
                            <Badge variant="outline">
                              {activity.severity.toUpperCase()}
                            </Badge>
                          </div>
                        </div>
                        
                        <p className="text-sm text-gray-700 mb-4">{activity.description}</p>
                        
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 text-sm mb-4">
                          <div className="flex items-center space-x-2">
                            <Globe className="h-4 w-4 text-muted-foreground" />
                            <span className="font-medium">Source:</span>
                            <span className="font-mono">{activity.source_ip}</span>
                          </div>
                          
                          <div className="flex items-center space-x-2">
                            <Target className="h-4 w-4 text-muted-foreground" />
                            <span className="font-medium">Target:</span>
                            <span className="font-mono">{activity.target_ip}</span>
                          </div>
                          
                          <div className="flex items-center space-x-2">
                            <Clock className="h-4 w-4 text-muted-foreground" />
                            <span className="font-medium">Detected:</span>
                            <span>{formatTimestamp(activity.timestamp)}</span>
                          </div>
                          
                          <div className="flex items-center space-x-2">
                            <Activity className="h-4 w-4 text-muted-foreground" />
                            <span className="font-medium">Events:</span>
                            <span>{activity.event_count}</span>
                          </div>
                        </div>
                        
                        <div className="flex items-center space-x-4 mb-4">
                          <div className="flex items-center space-x-2">
                            <span className="text-sm font-medium">Confidence:</span>
                            <Progress value={activity.confidence * 100} className="w-24" />
                            <span className="text-sm">{Math.round(activity.confidence * 100)}%</span>
                          </div>
                          
                          <div className="flex items-center space-x-2">
                            <span className="text-sm font-medium">Service:</span>
                            <Badge variant="secondary">{activity.target_service}</Badge>
                          </div>
                          
                          <div className="flex items-center space-x-2">
                            <span className="text-sm font-medium">Window:</span>
                            <span className="text-sm">{activity.time_window}</span>
                          </div>
                        </div>
                        
                        {activity.indicators && (
                          <div className="mb-4 p-4 bg-white bg-opacity-50 rounded border">
                            <h4 className="font-medium text-sm mb-3">Indicators:</h4>
                            <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
                              {Object.entries(activity.indicators).map(([key, value], indicatorIndex) => (
                                <div key={indicatorIndex} className="text-xs">
                                  <span className="font-medium capitalize">
                                    {key.replace('_', ' ')}:
                                  </span>
                                  <span className="ml-1">{value}</span>
                                </div>
                              ))}
                            </div>
                          </div>
                        )}
                        
                        {activity.mitigation_suggestions && activity.mitigation_suggestions.length > 0 && (
                          <div className="mb-4">
                            <h4 className="font-medium text-sm mb-2">Mitigation Suggestions:</h4>
                            <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
                              {activity.mitigation_suggestions.map((suggestion, suggestionIndex) => (
                                <div key={suggestionIndex} className="flex items-center space-x-2 text-xs">
                                  <CheckCircle className="h-3 w-3 text-green-600 flex-shrink-0" />
                                  <span>{suggestion}</span>
                                </div>
                              ))}
                            </div>
                          </div>
                        )}
                        
                        {activity.related_logs && activity.related_logs.length > 0 && (
                          <div>
                            <h4 className="font-medium text-sm mb-2">Related Logs:</h4>
                            <div className="flex flex-wrap gap-1">
                              {activity.related_logs.slice(0, 5).map((logId, logIndex) => (
                                <Badge key={logIndex} variant="outline" className="text-xs">
                                  {logId}
                                </Badge>
                              ))}
                              {activity.related_logs.length > 5 && (
                                <Badge variant="outline" className="text-xs">
                                  +{activity.related_logs.length - 5} more
                                </Badge>
                              )}
                            </div>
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

export default ActivitiesView

