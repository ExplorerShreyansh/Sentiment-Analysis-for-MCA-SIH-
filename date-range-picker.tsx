'use client';

import * as React from 'react';
import { format, subYears } from 'date-fns';
import { Calendar as CalendarIcon } from 'lucide-react';
import { DateRange } from 'react-day-picker';

import { cn } from '@/lib/utils';
import { Button } from '@/components/ui/button';
import { Calendar } from '@/components/ui/calendar';
import {
  Popover,
  PopoverContent,
  PopoverTrigger,
} from '@/components/ui/popover';

interface DateRangePickerProps extends React.HTMLAttributes<HTMLDivElement> {
    onDateChange?: (date: DateRange | undefined) => void;
    defaultDate?: DateRange;
}

export function DateRangePicker({
  className,
  onDateChange,
  defaultDate,
}: DateRangePickerProps) {
  const [date, setDate] = React.useState<DateRange | undefined>(
    defaultDate || {
      from: subYears(new Date(), 2),
      to: new Date(),
    }
  );
  
  React.useEffect(() => {
    if (defaultDate) {
      setDate(defaultDate);
    }
  }, [defaultDate]);

  const handleSelect = (selectedDate: DateRange | undefined) => {
      setDate(selectedDate);
      if (onDateChange) {
          onDateChange(selectedDate);
      }
  };

  return (
    <div className={cn('grid gap-2', className)}>
      <Popover>
        <PopoverTrigger asChild>
          <Button
            id="date"
            variant={'outline'}
            className={cn(
              'w-full sm:w-[300px] justify-start text-left font-normal bg-card',
              !date && 'text-muted-foreground'
            )}
          >
            <CalendarIcon className="mr-2 h-4 w-4" />
            {date?.from ? (
              date.to ? (
                <>
                  {format(date.from, 'LLL dd, y')} -{' '}
                  {format(date.to, 'LLL dd, y')}
                </>
              ) : (
                format(date.from, 'LLL dd, y')
              )
            ) : (
              <span>Pick a date</span>
            )}
          </Button>
        </PopoverTrigger>
        <PopoverContent className="w-auto p-0" align="end">
          <Calendar
            initialFocus
            mode="range"
            defaultMonth={date?.from}
            selected={date}
            onSelect={handleSelect}
            numberOfMonths={2}
            fromDate={subYears(new Date(), 2)}
            toDate={new Date()}
          />
        </PopoverContent>
      </Popover>
    </div>
  );
}
