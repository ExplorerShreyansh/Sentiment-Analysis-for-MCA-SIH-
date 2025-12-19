'use client';

import * as React from 'react';
import { Area, AreaChart, CartesianGrid, XAxis, YAxis, ResponsiveContainer, Legend } from 'recharts';

import {
  ChartContainer,
  ChartTooltip,
  ChartTooltipContent,
  ChartLegend,
  ChartLegendContent,
} from '@/components/ui/chart';
import { ChartConfig } from '@/components/ui/chart';

interface EmotionTrendChartProps {
    data: { date: string; [key: string]: any }[];
}

const emotionColors = [
    'hsl(39 100% 50%)',
    'hsl(142.1 70.6% 45.3%)',
    'hsl(0 84.2% 60.2%)',
    'hsl(48 100% 50%)',
    'hsl(217 91% 60%)',
    'hsl(110 84% 60%)',
    'hsl(25 95% 53%)',
    'hsl(170 80% 40%)',
    'hsl(262 85% 60%)',
];

export function EmotionTrendChart({ data }: EmotionTrendChartProps) {
    const emotions = React.useMemo(() => {
        if (data.length === 0) return [];
        return Object.keys(data[0]).filter(key => key !== 'date');
    }, [data]);

    const chartConfig: ChartConfig = React.useMemo(() => {
        return emotions.reduce((acc, emotion, index) => {
            acc[emotion] = {
                label: emotion.charAt(0).toUpperCase() + emotion.slice(1),
                color: emotionColors[index % emotionColors.length],
            };
            return acc;
        }, {} as ChartConfig);
    }, [emotions]);

  return (
    <ChartContainer config={chartConfig} className="h-[300px] w-full">
        <AreaChart
            accessibilityLayer
            data={data}
            margin={{
                left: 12,
                right: 12,
            }}
        >
            <CartesianGrid vertical={false} strokeDasharray="3 3" />
            <XAxis
                dataKey="date"
                tickLine={false}
                axisLine={false}
                tickMargin={8}
                tickFormatter={(value) => {
                    const date = new Date(value);
                    return date.toLocaleDateString('en-US', { month: 'short' });
                }}
            />
            <YAxis
                tickLine={false}
                axisLine={false}
                tickMargin={8}
                tickFormatter={(value) => `${value}`}
            />
            <ChartTooltip
                cursor={false}
                content={
                    <ChartTooltipContent
                        indicator="line"
                        labelFormatter={(label) => new Date(label).toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric'})}
                        formatter={(value, name) => `${value} comments`}
                    />
                }
            />
            <defs>
                {emotions.map((emotion) => (
                    <linearGradient key={emotion} id={`fill${emotion}`} x1="0" y1="0" x2="0" y2="1">
                        <stop offset="5%" stopColor={`var(--color-${emotion})`} stopOpacity={0.8}/>
                        <stop offset="95%" stopColor={`var(--color-${emotion})`} stopOpacity={0.1}/>
                    </linearGradient>
                ))}
            </defs>
            {emotions.map((emotion) => (
                 <Area
                    key={emotion}
                    dataKey={emotion}
                    type="natural"
                    fill={`url(#fill${emotion})`}
                    stroke={`var(--color-${emotion})`}
                    stackId="a"
                />
            ))}
            <ChartLegend content={<ChartLegendContent />} />
        </AreaChart>
    </ChartContainer>
  );
}
