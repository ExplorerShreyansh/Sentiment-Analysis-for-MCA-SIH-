'use client';

import * as React from 'react';
import { cn } from '@/lib/utils';

const colors = [
    'text-chart-1',
    'text-chart-5',
    'text-yellow-500',
    'text-primary',
    'text-green-500',
    'text-sky-500',
];

export function WordCloud({ data }: { data: any[] }) {
  if (!data || data.length === 0) {
    return <div>No word cloud data available</div>;
  }

  const processedData = React.useMemo(
    () =>
      data
        .map((item) => ({
          text: item.word || item.text,
          size: item.count || item.size || 1,
        }))
        .sort((a, b) => b.size - a.size),
    [data]
  );

  const words = React.useMemo(() => {
    if (!processedData.length) return null;

    const maxFontSize = 36; // Reduce further for less overlap
    const minFontSize = 12;
    const circleRadius = 140; // Slightly larger circle

    const maxScore = processedData[0].size;
    const minScore = processedData[processedData.length - 1].size;

    const getFontSize = (size: number) => {
      if (maxScore === minScore) return minFontSize;
      return minFontSize + ((size - minScore) / (maxScore - minScore)) * (maxFontSize - minFontSize);
    };

    // Improved spiral with vertical offset and angle randomization
    const positions = processedData.map((_, i) => {
      // Golden angle + random jitter
      const angle = ((i * 137.5) + Math.random() * 15) * Math.PI / 180;
      const fontSize = getFontSize(processedData[i].size);
      const maxAllowedRadius = circleRadius - fontSize;
      const radius = Math.sqrt((i + 1) / processedData.length) * maxAllowedRadius;
      // Alternate vertical offset for even/odd words
      const yOffset = (i % 2 === 0 ? 1 : -1) * fontSize * 0.3;
      return {
        x: radius * Math.cos(angle),
        y: radius * Math.sin(angle) + yOffset,
      };
    });

    return (
      <div className="relative w-full h-full flex items-center justify-center">
        {processedData.map((word, i) => {
          const fontSize = getFontSize(word.size);
          const position = positions[i];
          return (
            <span
              key={`${word.text}-${word.size}-${i}`}
              className={cn(
                colors[i % colors.length],
                "font-bold absolute transition-all duration-300 hover:scale-110 cursor-default"
              )}
              style={{
                left: `50%`,
                top: `50%`,
                transform: `translate(-50%, -50%) translate(${position.x}px, ${position.y}px)`,
                fontSize: `${fontSize}px`,
                opacity: 0.7 + (word.size / maxScore) * 0.3,
                zIndex: Math.round(fontSize),
                whiteSpace: 'nowrap',
                pointerEvents: 'auto',
              }}
            >
              {word.text}
            </span>
          );
        })}
      </div>
    );
  }, [processedData]);

  return (
    <div className="relative flex items-center justify-center h-[300px] w-full">
      <div className="absolute inset-0 m-auto w-[300px] h-[300px] border-2 border-primary/20 rounded-full pointer-events-none" />
      {words}
    </div>
  );
}
