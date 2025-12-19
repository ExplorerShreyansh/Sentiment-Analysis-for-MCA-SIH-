'use client';

import * as React from 'react';
import { Area, AreaChart, CartesianGrid, XAxis, YAxis, ResponsiveContainer, Tooltip, defs, linearGradient, stop } from 'recharts';

import {
  ChartContainer,
  ChartTooltip,
  ChartTooltipContent,
} from '@/components/ui/chart';
import { ChartConfig } from '@/components/ui/chart';

interface SentimentTrendChartProps {
    data: { date: string; positive: number; negative: number; neutral: number }[];
}

const chartConfig = {
  positive: {
    label: 'Positive',
    color: 'hsl(142.1 70.6% 45.3%)',
  },
  negative: {
    label: 'Negative',
    color: 'hsl(0 84.2% 60.2%)',
  },
  neutral: {
    label: 'Neutral',
    color: 'hsl(0 0% 63%)',
  },
} satisfies ChartConfig;

export function SentimentTrendChart({ data }: SentimentTrendChartProps) {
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
                    return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
                }}
            />
            <YAxis
                tickLine={false}
                axisLine={false}
                tickMargin={8}
                tickFormatter={(value) => `${value}%`}
            />
            <Tooltip
                cursor={false}
                content={
                    <ChartTooltipContent
                        indicator="line"
                        labelFormatter={(label) => new Date(label).toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric'})}
                        formatter={(value, name) => `${value}%`}
                    />
                }
            />
            <defs>
                <linearGradient id="fillPositive" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="var(--color-positive)" stopOpacity={0.8}/>
                    <stop offset="95%" stopColor="var(--color-positive)" stopOpacity={0.1}/>
                </linearGradient>
                <linearGradient id="fillNegative" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="var(--color-negative)" stopOpacity={0.8}/>
                    <stop offset="95%" stopColor="var(--color-negative)" stopOpacity={0.1}/>
                </linearGradient>
                <linearGradient id="fillNeutral" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="var(--color-neutral)" stopOpacity={0.8}/>
                    <stop offset="95%" stopColor="var(--color-neutral)" stopOpacity={0.1}/>
                </linearGradient>
            </defs>
            <Area
                dataKey="positive"
                type="natural"
                fill="url(#fillPositive)"
                stroke="var(--color-positive)"
                stackId="a"
            />
            <Area
                dataKey="negative"
                type="natural"
                fill="url(#fillNegative)"
                stroke="var(--color-negative)"
                stackId="a"
            />
            <Area
                dataKey="neutral"
                type="natural"
                fill="url(#fillNeutral)"
                stroke="var(--color-neutral)"
                stackId="a"
            />
        </AreaChart>
    </ChartContainer>
  );
}
