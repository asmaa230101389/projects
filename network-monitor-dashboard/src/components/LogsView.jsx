import { useState, useEffect } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { Button } from '@/components/ui/button.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select.jsx'
import { 
  Search, Filter, RefreshCw, Download, 
  Clock, Server, Globe, AlertTriangle 
} from 'lucide-react'

const LogsView = () => {
  const [logs, setLogs] = useState([])
  const [loading, setLoading] = useState(true)
  const [filters, setFilters] = useState({
    search: '',
    log_level: '',
    event_type: '',
    source_ip: '',
    suspicious_only: false
  })
  const [pagination, setPagination] = useState({
    limit: 50,
    offset: 0,
    total_count: 0
  })

  useEffect(() => {
    fetchLogs()
  }, [filters, pagination.offset])

  const fetchLogs = async () => {
    setLoading(true)
    try {
      const params = new URLSearchParams({
        limit: pagination.limit,
        offset: pagination.offset,
        ...Object.fromEntries(Object.entries(filters).filter(([_, v]) => v !== '' && v !== false))
      })

      const response = await fetch(`/api/logs?${params}`)
      if (response.ok) {
        const data = await response.json()
        setLogs(data.logs || [])
        setPagination(prev => ({
          ...prev,
          total_count: data.total_count || 0
        }))
      }
    } catch (error) {
      console.error('Failed to fetch logs:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleFilterChange = (key, value) => {
    setFilters(prev => ({ ...prev, [key]: value }))
    setPagination(prev => ({ ...prev, offset: 0 })) // Reset to first page
  }

  const handlePageChange = (direction) => {
    const newOffset = direction === 'next' 
      ? pagination.offset + pagination.limit
      : Math.max(0, pagination.offset - pagination.limit)
    
    setPagination(prev => ({ ...prev, offset: newOffset }))
  }

  const getSeverityColor = (level) => {
    const colors = {
      'DEBUG': 'bg-gray-100 text-gray-800',
      'INFO': 'bg-blue-100 text-blue-800',
      'WARN': 'bg-yellow-100 text-yellow-800',
      'ERROR': 'bg-red-100 text-red-800',
      'CRITICAL': 'bg-red-200 text-red-900'
    }
    return colors[level] || 'bg-gray-100 text-gray-800'
  }

  const formatTimestamp = (timestamp) => {
    return new Date(timestamp).toLocaleString()
  }

  const exportLogs = () => {
    const csvContent = [
      ['Timestamp', 'Level', 'Event Type', 'Source IP', 'Destination IP', 'Message', 'Device', 'Suspicious'].join(','),
      ...logs.map(log => [
        log['@timestamp'],
        log.log_level,
        log.event_type,
        log.source_ip,
        log.destination_ip || '',
        `"${log.message}"`,
        log.device_name,
        log.is_suspicious
      ].join(','))
    ].join('\n')

    const blob = new Blob([csvContent], { type: 'text/csv' })
    const url = window.URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `network_logs_${new Date().toISOString().split('T')[0]}.csv`
    a.click()
    window.URL.revokeObjectURL(url)
  }

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
          <h2 className="text-2xl font-bold">System Logs</h2>
          <p className="text-muted-foreground">
            Monitor and analyze system log entries in real-time
          </p>
        </div>
        <div className="flex items-center space-x-2">
          <Button onClick={fetchLogs} variant="outline" size="sm">
            <RefreshCw className="h-4 w-4 mr-2" />
            Refresh
          </Button>
          <Button onClick={exportLogs} variant="outline" size="sm">
            <Download className="h-4 w-4 mr-2" />
            Export
          </Button>
        </div>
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
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Search</label>
              <div className="relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                <Input
                  placeholder="Search logs..."
                  value={filters.search}
                  onChange={(e) => handleFilterChange('search', e.target.value)}
                  className="pl-10"
                />
              </div>
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium">Log Level</label>
              <Select value={filters.log_level} onValueChange={(value) => handleFilterChange('log_level', value)}>
                <SelectTrigger>
                  <SelectValue placeholder="All levels" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="">All levels</SelectItem>
                  <SelectItem value="DEBUG">DEBUG</SelectItem>
                  <SelectItem value="INFO">INFO</SelectItem>
                  <SelectItem value="WARN">WARN</SelectItem>
                  <SelectItem value="ERROR">ERROR</SelectItem>
                  <SelectItem value="CRITICAL">CRITICAL</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium">Event Type</label>
              <Select value={filters.event_type} onValueChange={(value) => handleFilterChange('event_type', value)}>
                <SelectTrigger>
                  <SelectValue placeholder="All events" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="">All events</SelectItem>
                  <SelectItem value="network_connection">Network Connection</SelectItem>
                  <SelectItem value="login_attempt">Login Attempt</SelectItem>
                  <SelectItem value="file_access">File Access</SelectItem>
                  <SelectItem value="http_request">HTTP Request</SelectItem>
                  <SelectItem value="ssh_connection">SSH Connection</SelectItem>
                </SelectContent>
              </Select>
            </div>

            <div className="space-y-2">
              <label className="text-sm font-medium">Source IP</label>
              <Input
                placeholder="e.g., 192.168.1.1"
                value={filters.source_ip}
                onChange={(e) => handleFilterChange('source_ip', e.target.value)}
              />
            </div>
          </div>

          <div className="mt-4 flex items-center space-x-4">
            <label className="flex items-center space-x-2">
              <input
                type="checkbox"
                checked={filters.suspicious_only}
                onChange={(e) => handleFilterChange('suspicious_only', e.target.checked)}
                className="rounded"
              />
              <span className="text-sm">Show suspicious logs only</span>
            </label>
          </div>
        </CardContent>
      </Card>

      {/* Logs Table */}
      <Card>
        <CardHeader>
          <div className="flex justify-between items-center">
            <div>
              <CardTitle>Log Entries</CardTitle>
              <CardDescription>
                Showing {pagination.offset + 1}-{Math.min(pagination.offset + pagination.limit, pagination.total_count)} of {pagination.total_count} logs
              </CardDescription>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="space-y-4">
              {[...Array(10)].map((_, i) => (
                <div key={i} className="animate-pulse">
                  <div className="h-16 bg-gray-200 rounded"></div>
                </div>
              ))}
            </div>
          ) : (
            <div className="space-y-2">
              {logs.map((log, index) => (
                <div 
                  key={index} 
                  className={`p-4 rounded-lg border transition-colors hover:bg-gray-50 ${
                    log.is_suspicious ? 'border-red-200 bg-red-50' : 'border-gray-200'
                  }`}
                >
                  <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
                    <div className="flex-1 space-y-2">
                      <div className="flex items-center space-x-3">
                        <Badge className={getSeverityColor(log.log_level)}>
                          {log.log_level}
                        </Badge>
                        <Badge variant="outline">{log.event_type.replace('_', ' ')}</Badge>
                        {log.is_suspicious && (
                          <Badge variant="destructive">
                            <AlertTriangle className="h-3 w-3 mr-1" />
                            Suspicious
                          </Badge>
                        )}
                      </div>
                      
                      <p className="text-sm font-medium">{log.message}</p>
                      
                      <div className="flex flex-wrap items-center gap-4 text-xs text-muted-foreground">
                        <div className="flex items-center space-x-1">
                          <Clock className="h-3 w-3" />
                          <span>{formatTimestamp(log['@timestamp'])}</span>
                        </div>
                        <div className="flex items-center space-x-1">
                          <Globe className="h-3 w-3" />
                          <span>{log.source_ip}</span>
                          {log.destination_ip && (
                            <>
                              <span>→</span>
                              <span>{log.destination_ip}</span>
                            </>
                          )}
                        </div>
                        <div className="flex items-center space-x-1">
                          <Server className="h-3 w-3" />
                          <span>{log.device_name}</span>
                        </div>
                        {log.threat_score && (
                          <div className="flex items-center space-x-1">
                            <span>Threat Score: {log.threat_score}</span>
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

export default LogsView

