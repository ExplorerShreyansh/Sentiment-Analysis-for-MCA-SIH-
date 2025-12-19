'use client';

import { Pie, PieChart, Cell, Tooltip, Legend } from 'recharts';
import * as React from 'react';
import {
  ChartContainer,
  ChartTooltipContent,
} from '@/components/ui/chart';
import { ChartConfig } from '@/components/ui/chart';

interface EmotionPieChartProps {
  data: { emotion: string; value: number; fill: string }[];
}

const RADIAN = Math.PI / 180;
const renderCustomizedLabel = ({ cx, cy, midAngle, innerRadius = 0, outerRadius = 0, percent, index, payload }: any) => {
  const radius = outerRadius * 0.6;
  const x = cx + radius * Math.cos(-midAngle * RADIAN);
  const y = cy + radius * Math.sin(-midAngle * RADIAN);

  if (percent < 0.05) return null; // Don't render label for small slices

  return (
    <text
      x={x}
      y={y}
      fill="white"
      textAnchor="middle"
      dominantBaseline="central"
      className="text-xs font-bold"
    >
      {`${(percent * 100).toFixed(0)}%`}
    </text>
  );
};




const COLORS = {
  positive: '#22c55e',
  negative: '#ef4444',
  neutral: '#a3a3a3',
};

export function SentimentPieChart({ data }: { data: any[] }) {
  if (!data || data.length === 0) {
    return <div>No sentiment data available</div>;
  }

  // Map API data to chart format
  const chartData = data.map(item => ({
    label: item.label.charAt(0).toUpperCase() + item.label.slice(1),
    value: item.count,
    color: COLORS[item.label] || '#8884d8',
  }));

  // Replace below with your chart library code
  return (
    <div>
      {chartData.map((item, idx) => (
        <div key={item.label} style={{ color: item.color }}>
          {item.label}: {item.value}
        </div>
      ))}
      {/* Replace above with actual pie chart */}
    </div>
  );
}


const EMOTION_COLORS = {
  joy: '#facc15',
  sadness: '#3b82f6',
  anger: '#ef4444',
  fear: '#a21caf',
};

export function EmotionPieChart({ data }: { data: any[] }) {
  if (!data || data.length === 0) {
    return <div>No emotion data available</div>;
  }

  const chartData = data.map(item => ({
    name: item.label.charAt(0).toUpperCase() + item.label.slice(1),
    value: item.count,
    color: EMOTION_COLORS[item.label] || '#8884d8',
  }));

  return (
    <PieChart width={250} height={250}>
      <Pie
        data={chartData}
        dataKey="value"
        nameKey="name"
        cx="50%"
        cy="50%"
        outerRadius={100}
        label
      >
        {chartData.map((entry, index) => (
          <Cell key={`cell-${index}`} fill={entry.color} />
        ))}
      </Pie>
      <Tooltip />
      <Legend />
    </PieChart>
  );
}

