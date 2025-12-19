'use client';

import { PieChart, Pie, Cell, Tooltip, Legend } from 'recharts';
import * as React from 'react';

import {
  ChartContainer,
  ChartTooltipContent,
  ChartLegend,
  ChartLegendContent,
} from '@/components/ui/chart';
import { ChartConfig } from '@/components/ui/chart';

interface SentimentPieChartProps {
  data: { sentiment: string; value: number; fill: string }[];
}

const RADIAN = Math.PI / 180;
const renderCustomizedLabel = ({ cx, cy, midAngle, innerRadius = 0, outerRadius = 0, percent, index, payload }: any) => {
  const radius = outerRadius * 0.6;
  const x = cx + radius * Math.cos(-midAngle * RADIAN);
  const y = cy + radius * Math.sin(-midAngle * RADIAN);

  if (percent < 0.05) return null;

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


export function SentimentPieChart({ data }: SentimentPieChartProps) {
  if (!data || data.length === 0) {
    return <div>No sentiment data available</div>;
  }

  const totalValue = React.useMemo(() => {
    return data.reduce((acc, curr) => acc + curr.value, 0);
  }, [data]);

  const COLORS = {
    positive: '#22c55e',
    negative: '#ef4444',
    neutral: '#a3a3a3',
  };

  const chartData = data.map(item => ({
    name: item.label.charAt(0).toUpperCase() + item.label.slice(1),
    value: item.count,
    color: COLORS[item.label] || '#8884d8',
  }));

  const chartConfig = data.reduce((acc, item) => {
    console.log("item: ", item.label);
    const sentiment = item.label || item.sentiment || ''; // fallback for mock data
    acc[sentiment] = {
      label: sentiment.charAt(0).toUpperCase() + sentiment.slice(1),
      color: item.fill,
    };
    return acc;
  }, {} as ChartConfig);

  return (
    <ChartContainer
      config={chartConfig}
      className="mx-auto aspect-square h-[250px]"
    >
      <PieChart>
        <Tooltip
          cursor={false}
          content={<ChartTooltipContent
             formatter={(value, name) => `${value} (${((value / totalValue) * 100).toFixed(0)}%)`}
             nameKey="sentiment"
          />}
        />
        <Pie
          data={chartData}
          dataKey="value"
          nameKey="name"
          cx="50%"
          cy="50%"
          outerRadius={100}
          labelLine={false}
          label={renderCustomizedLabel}
        >
          {chartData.map((entry, index) => (
            <Cell key={`cell-${index}`} fill={entry.color} />
          ))}
        </Pie>
        <ChartLegend
            content={<ChartLegendContent nameKey="sentiment" />}
            className="-translate-y-2 flex-wrap gap-2 [&>*]:basis-1/3 [&>*]:justify-center"
        />
      </PieChart>
    </ChartContainer>
  );
}
