# src/pages/Energy.jsx
import { useEffect, useState } from 'react'
import axios from 'axios'

export default function Energy() {
  const [readings, setReadings] = useState([])
  const [forecast, setForecast] = useState(null)

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await axios.get('/api/energy/readings', {
          params: { meter_id: 1, start: new Date(Date.now() - 24 * 60 * 60 * 1000).toISOString(), end: new Date().toISOString() }
        })
        setReadings(res.data)
        const f = await axios.get('/api/energy/predict', { params: { meter_id: 1 } })
        setForecast(f.data)
      } catch (e) {
        console.error(e)
      }
    }
    fetchData()
  }, [])

  return (
    <div>
      <h2>Energy Readings</h2>
      <ul>
        {readings.map(r => (
          <li key={r.id}>{r.timestamp}: {r.value}</li>
        ))}
      </ul>
      {forecast && (
        <div>
          <h3>Next Hour Forecast</h3>
          <p>{forecast.timestamp}: {forecast.forecast}</p>
        </div>
      )}
    </div>
  )
}
