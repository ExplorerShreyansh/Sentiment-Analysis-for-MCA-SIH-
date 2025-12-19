'use client';

import { useState } from 'react';
import {
  Sheet,
  SheetContent,
  SheetDescription,
  SheetHeader,
  SheetTitle,
  SheetTrigger,
} from '@/components/ui/sheet';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar';
import { Bot, Loader2, MessageSquare, Send, User } from 'lucide-react';
import { cn } from '@/lib/utils';
import { answerCorporateQuestion } from '@/app/actions';
import { useToast } from '@/hooks/use-toast';

interface Message {
  id: string;
  text: string;
  sender: 'user' | 'bot';
}

export function AiChatSheet() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const { toast } = useToast();

  const handleSendMessage = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage: Message = { id: Date.now().toString(), text: input, sender: 'user' };
    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);

    const result = await answerCorporateQuestion(input);
    
    setIsLoading(false);

    if (result.error) {
      toast({
        variant: 'destructive',
        title: 'Error',
        description: result.error,
      });
      const errorMessage: Message = { id: Date.now().toString() + 'e', text: "Sorry, I couldn't process that. " + result.error, sender: 'bot' };
      setMessages((prev) => [...prev, errorMessage]);
    } else if (result.answer) {
      const botMessage: Message = { id: Date.now().toString() + 'b', text: result.answer, sender: 'bot' };
      setMessages((prev) => [...prev, botMessage]);
    }
  };

  return (
    <Sheet>
      <SheetTrigger asChild>
        <Button variant="ghost" size="icon">
          <Bot className="h-5 w-5" />
          <span className="sr-only">Open AI Chat</span>
        </Button>
      </SheetTrigger>
      <SheetContent className="w-full sm:max-w-lg flex flex-col">
        <SheetHeader>
          <SheetTitle>AI Q&amp;A Assistant</SheetTitle>
          <SheetDescription>
            Ask questions about corporate regulations and processes.
          </SheetDescription>
        </SheetHeader>
        <div className="flex-1 flex flex-col-reverse overflow-hidden">
            <ScrollArea className="flex-1 p-4 -mx-4">
            <div className="space-y-4">
                {messages.map((message) => (
                <div
                    key={message.id}
                    className={cn(
                    'flex items-start gap-3',
                    message.sender === 'user' ? 'justify-end' : 'justify-start'
                    )}
                >
                    {message.sender === 'bot' && (
                    <Avatar className="h-8 w-8">
                        <AvatarFallback><Bot className="h-4 w-4" /></AvatarFallback>
                    </Avatar>
                    )}
                    <div
                    className={cn(
                        'rounded-lg p-3 max-w-sm',
                        message.sender === 'user'
                        ? 'bg-primary text-primary-foreground'
                        : 'bg-muted'
                    )}
                    >
                    <p className="text-sm">{message.text}</p>
                    </div>
                    {message.sender === 'user' && (
                    <Avatar className="h-8 w-8">
                        <AvatarFallback><User className="h-4 w-4" /></AvatarFallback>
                    </Avatar>
                    )}
                </div>
                ))}
                {isLoading && (
                    <div className="flex items-start gap-3 justify-start">
                        <Avatar className="h-8 w-8">
                            <AvatarFallback><Bot className="h-4 w-4" /></AvatarFallback>
                        </Avatar>
                        <div className="rounded-lg p-3 bg-muted flex items-center">
                            <Loader2 className="h-5 w-5 animate-spin" />
                        </div>
                    </div>
                )}
            </div>
            </ScrollArea>
        </div>
        <form onSubmit={handleSendMessage} className="flex w-full items-center space-x-2 p-2 border-t">
          <Input
            id="message"
            placeholder="Type your question..."
            className="flex-1"
            autoComplete="off"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            disabled={isLoading}
          />
          <Button type="submit" size="icon" disabled={isLoading}>
            <Send className="h-4 w-4" />
            <span className="sr-only">Send</span>
          </Button>
        </form>
      </SheetContent>
    </Sheet>
  );
}
