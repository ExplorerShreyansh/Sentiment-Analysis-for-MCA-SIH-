'use client';

import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from '@/components/ui/card';
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from '@/components/ui/collapsible';
import { Textarea } from '@/components/ui/textarea';
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from '@/components/ui/tooltip';
import { cn } from '@/lib/utils';
import { ThumbsDown, ThumbsUp, User, Calendar, Hash, MessageSquare, ChevronDown, Bot, CheckCircle, AlertCircle, Flag } from 'lucide-react';
import { useState, useMemo } from 'react';
import { useToast } from '@/hooks/use-toast';
import { AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader, AlertDialogTitle } from '@/components/ui/alert-dialog';
import { RadioGroup, RadioGroupItem } from '@/components/ui/radio-group';
import { Label } from '@/components/ui/label';

interface CommentCardProps {
  comment: any; // Accept any to support server data shape
}

const sentimentColorMap = {
  positive: 'bg-blue-100 text-blue-800 border-blue-200 dark:bg-blue-900/50 dark:text-blue-300 dark:border-blue-700',
  negative: 'bg-orange-100 text-orange-800 border-orange-200 dark:bg-orange-900/50 dark:text-orange-300 dark:border-orange-700',
  neutral: 'bg-gray-100 text-gray-800 border-gray-200 dark:bg-gray-700/50 dark:text-gray-300 dark:border-gray-500',
  're-evaluating': 'bg-yellow-100 text-yellow-800 border-yellow-200 dark:bg-yellow-900/50 dark:text-yellow-300 dark:border-yellow-700',
};

const emotionColorMap: { [key: string]: string } = {
  frustration: 'bg-orange-100 text-orange-800 border-orange-200 dark:bg-orange-900/50 dark:text-orange-300 dark:border-orange-700',
  satisfaction: 'bg-teal-100 text-teal-800 border-teal-200 dark:bg-teal-900/50 dark:text-teal-300 dark:border-teal-700',
  anger: 'bg-rose-100 text-rose-800 border-rose-200 dark:bg-rose-900/50 dark:text-rose-300 dark:border-rose-700',
  anxiety: 'bg-amber-100 text-amber-800 border-amber-200 dark:bg-amber-900/50 dark:text-amber-300 dark:border-amber-700',
  curiosity: 'bg-sky-100 text-sky-800 border-sky-200 dark:bg-sky-900/50 dark:text-sky-300 dark:border-sky-700',
  excitement: 'bg-lime-100 text-lime-800 border-lime-200 dark:bg-lime-900/50 dark:text-lime-300 dark:border-lime-700',
  disappointment: 'bg-stone-100 text-stone-800 border-stone-200 dark:bg-stone-900/50 dark:text-stone-300 dark:border-stone-700',
  appreciation: 'bg-emerald-100 text-emerald-800 border-emerald-200 dark:bg-emerald-900/50 dark:text-emerald-300 dark:border-emerald-700',
  confusion: 'bg-purple-100 text-purple-800 border-purple-200 dark:bg-purple-900/50 dark:text-purple-300 dark:border-purple-700',
  joy: 'bg-green-100 text-green-800 border-green-200 dark:bg-green-900/50 dark:text-green-300 dark:border-green-700',
};

const replyStatusMap = {
    'pending': 'bg-red-100 text-red-800 border-red-200',
    'replied': 'bg-green-100 text-green-800 border-green-200',
};

const KEYWORDS = ['penalty', 'compliance', 'fine', 'deadline', 'error', 'slow', 'crash'];


function SentimentFeedback({ commentText, onReevaluation }: { commentText: string, onReevaluation: (data: any) => void }) {
  const { toast } = useToast();
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [newSentiment, setNewSentiment] = useState<'positive' | 'negative' | 'neutral' | ''>('');
  
  const handleThumbsUp = () => {
    toast({
      title: "✅ Thank you!",
      description: "Your feedback has been recorded.",
    });
  };

  const handleThumbsDown = () => {
    setIsModalOpen(true);
  };

  const handleReport = () => {
    toast({
        variant: "destructive",
        title: "🚩 Comment Reported",
        description: "This comment has been flagged for further review.",
    });
  };
  
  const handleCorrectionSubmit = async () => {
    if (!newSentiment) return;

    // This is a mock re-evaluation for demo purposes
    const result = {
      error: null,
      data: {
        sentiment: newSentiment,
        emotion: "re-evaluating",
        reasoning: `Sentiment has been manually corrected to ${newSentiment}. The system will re-evaluate for more detailed insights.`
      }
    };

    if(result.error) {
        toast({
            variant: "destructive",
            title: "Evaluation Failed",
            description: result.error,
        });
    } else if (result.data) {
        toast({
            title: "🙏 Your correction has been recorded.",
            description: "The system will re-evaluate this comment.",
        });
        onReevaluation(result.data);
    }
    setIsModalOpen(false);
    setNewSentiment('');
  };

  return (
    <TooltipProvider>
     <div className="flex items-center gap-1">
        <Tooltip>
          <TooltipTrigger asChild>
            <Button
              onClick={handleThumbsUp}
              variant="ghost"
              size="icon"
              className="h-7 w-7 hover:bg-green-100 dark:hover:bg-green-900/50"
              aria-label="Correct sentiment"
            >
              <ThumbsUp className="h-4 w-4 text-green-600" />
            </Button>
          </TooltipTrigger>
          <TooltipContent><p>Correct sentiment</p></TooltipContent>
        </Tooltip>
         <Tooltip>
          <TooltipTrigger asChild>
            <Button
              onClick={handleThumbsDown}
              variant="ghost"
              size="icon"
              className="h-7 w-7 hover:bg-red-100 dark:hover:bg-red-900/50"
              aria-label="Incorrect sentiment"
            >
              <ThumbsDown className="h-4 w-4 text-red-600" />
            </Button>
          </TooltipTrigger>
          <TooltipContent><p>Incorrect sentiment</p></TooltipContent>
        </Tooltip>
        {/* <Tooltip>
          <TooltipTrigger asChild>
            <Button
              onClick={handleReport}
              variant="ghost"
              size="icon"
              className="h-7 w-7 hover:bg-yellow-100 dark:hover:bg-yellow-900/50"
              aria-label="Report comment"
            >
              <Flag className="h-4 w-4 text-yellow-600" />
            </Button>
          </TooltipTrigger>
          <TooltipContent><p>Report comment</p></TooltipContent>
        </Tooltip> */}
      </div>
      <AlertDialog open={isModalOpen} onOpenChange={setIsModalOpen}>
        <AlertDialogContent>
          <AlertDialogHeader>
            <AlertDialogTitle>Which sentiment is correct for this comment?</AlertDialogTitle>
            <AlertDialogDescription>
              Your feedback helps us make SentiSense smarter.
            </AlertDialogDescription>
          </AlertDialogHeader>
          <div className="py-4">
            <RadioGroup onValueChange={(value) => setNewSentiment(value as any)} value={newSentiment} className="text-foreground">
              <div className="flex items-center space-x-2">
                <RadioGroupItem value="positive" id="r1" />
                <Label htmlFor="r1" className="text-foreground dark:text-white">Positive</Label>
              </div>
              <div className="flex items-center space-x-2">
                <RadioGroupItem value="negative" id="r2" />
                <Label htmlFor="r2" className="text-foreground dark:text-white">Negative</Label>
              </div>
              <div className="flex items-center space-x-2">
                <RadioGroupItem value="neutral" id="r3" />
                <Label htmlFor="r3" className="text-foreground dark:text-white">Neutral</Label>
              </div>
            </RadioGroup>
          </div>
          <AlertDialogFooter>
            <AlertDialogCancel onClick={() => setNewSentiment('')}>Cancel</AlertDialogCancel>
            <AlertDialogAction onClick={handleCorrectionSubmit} disabled={!newSentiment}>Confirm</AlertDialogAction>
          </AlertDialogFooter>
        </AlertDialogContent>
      </AlertDialog>
    </TooltipProvider>
  );
}

const HighlightedComment = ({ text }: { text: string }) => {
    const parts = useMemo(() => {
        const regex = new RegExp(`(${KEYWORDS.join('|')})`, 'gi');
        return text.split(regex);
    }, [text]);

    return (
        <span>
            {parts.map((part, index) =>
                KEYWORDS.includes(part.toLowerCase()) ? (
                    <mark key={index} className="bg-yellow-200 dark:bg-yellow-800/70 rounded px-1">
                        {part}
                    </mark>
                ) : (
                    part
                )
            )}
        </span>
    );
};

export function CommentCard({ comment: initialComment }: CommentCardProps) {
  // Map server fields to UI fields
  const mappedComment = {
    id: initialComment.id,
    serial: initialComment.comment_id || initialComment.id,
    comment: initialComment.comment_text,
    sentiment: initialComment.sentiment_label,
    emotion: initialComment.emotion_label,
    summary: initialComment.summary,
    date: initialComment.comment_date,
    replyStatus: initialComment.reply_status || 'pending', // fallback if not present
    sender: {
      name: initialComment.sender_name || 'N/A',
      companyName: initialComment.sender_company || 'N/A',
      complaintId: initialComment.complaint_id || initialComment.comment_id || initialComment.id,
    },
  };

  const [comment, setComment] = useState(mappedComment);
  const [isCommentOpen, setIsCommentOpen] = useState(false);
  const [isReplyOpen, setIsReplyOpen] = useState(false);
  
  const handleReevaluation = (data: { sentiment: string, emotion: string, reasoning: string }) => {
    setComment(prev => ({
        ...prev,
        sentiment: 're-evaluating',
        summary: `User corrected sentiment to ${data.sentiment}. ${data.reasoning}`,
    }));

    setTimeout(() => {
      setComment(prev => ({
        ...prev,
        sentiment: data.sentiment.toLowerCase() as 'positive' | 'negative' | 'neutral',
        emotion: prev.emotion,
        summary: data.reasoning,
      }))
    }, 2000);
  };

  const formattedDate = new Date(comment.date).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });

  return (
    <Card className="overflow-hidden shadow-md hover:shadow-xl transition-shadow duration-300">
      <CardHeader className="flex flex-row items-center justify-between p-4 bg-muted/30 border-b">
        <div className="flex items-center gap-3">
          <div className="flex items-center justify-center w-8 h-8 rounded-full bg-primary/10 text-primary font-bold">{comment.serial}</div>
          <CardTitle className="text-base font-semibold">Comment</CardTitle>
        </div>
         <Badge className={cn(replyStatusMap[comment.replyStatus])}>
           {comment.replyStatus === 'replied' ? 
            <CheckCircle className="w-3.5 h-3.5 mr-1.5" /> : 
            <AlertCircle className="w-3.5 h-3.5 mr-1.5" />}
           {comment.replyStatus === 'replied' ? 'Replied' : 'Pending Reply'}
        </Badge>
      </CardHeader>
      
      <CardContent className="p-4 grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="md:col-span-2 space-y-4">
           <Collapsible open={isCommentOpen} onOpenChange={setIsCommentOpen}>
             <div className={cn("relative text-sm text-gray-700 dark:text-gray-300")}>
                <div className={cn(!isCommentOpen && "line-clamp-4")}>
                    <HighlightedComment text={comment.comment} />
                </div>
                 {!isCommentOpen && comment.comment.length > 400 && <div className="absolute bottom-0 left-0 w-full h-8 bg-gradient-to-t from-card to-transparent" />}
                <CollapsibleContent>
                    <HighlightedComment text={comment.comment} />
                </CollapsibleContent>
              </div>
              
            {(comment.comment.length > 400 || isCommentOpen) && (
             <CollapsibleTrigger asChild>
                <Button variant="link" size="sm" className="p-0 h-auto mt-2 text-primary">
                    {isCommentOpen ? 'Read Less' : 'Read More'}
                    <ChevronDown className={cn("h-4 w-4 ml-1 transition-transform", isCommentOpen && "rotate-180")} />
                </Button>
             </CollapsibleTrigger>
            )}
           </Collapsible>
            
            <div className="bg-yellow-50/50 dark:bg-yellow-900/10 p-3 rounded-lg border border-yellow-200/50 dark:border-yellow-500/20">
                <h4 className="text-xs font-semibold flex items-center mb-1"><Bot className="w-4 h-4 mr-2 text-yellow-600"/> AI Generated Summary</h4>
                <p className="text-sm italic text-muted-foreground line-clamp-4">{comment.summary}</p>
            </div>
        </div>
        
        <aside className="md:col-span-1 space-y-4 md:border-l md:-ml-2 md:pl-4">
            <div>
                <h4 className="font-semibold text-sm mb-2">Sender Details</h4>
                <div className="text-xs text-muted-foreground space-y-1.5">
                    <p className="flex items-center"><User className="w-3.5 h-3.5 mr-2 text-primary/80"/>{comment.sender.name}</p>
                    <p className="flex items-center"><Hash className="w-3.5 h-3.5 mr-2 text-primary/80" />{comment.serial}</p>
                    <p className="flex items-center"><Calendar className="w-3.5 h-3.5 mr-2 text-primary/80" />{formattedDate}</p>
                </div>
            </div>
             <div>
                <h4 className="font-semibold text-sm mb-2">Analysis</h4>
                <div className="flex items-start gap-4">
                    <div className="space-y-1">
                        <p className="text-xs text-muted-foreground">Sentiment</p>
                        <Badge variant="outline" className={cn("capitalize", sentimentColorMap[comment.sentiment as keyof typeof sentimentColorMap])}>{comment.sentiment}</Badge>
                    </div>
                    <div className="space-y-1">
                        <p className="text-xs text-muted-foreground">Emotion</p>
                        <Badge variant="outline" className={cn("capitalize", emotionColorMap[comment.emotion] || 'bg-gray-100')}>{comment.emotion}</Badge>
                    </div>
                </div>
            </div>
             <div className="flex flex-col items-start">
                <h4 className="font-semibold text-sm mb-2">Sentiment Remark</h4>
                <div className="flex items-center">
                    <SentimentFeedback commentText={comment.comment} onReevaluation={handleReevaluation} />
                </div>
            </div>
        </aside>
      </CardContent>

      <CardFooter className="p-4 border-t bg-muted/30">
        <Collapsible open={isReplyOpen} onOpenChange={setIsReplyOpen} className="w-full">
            <CollapsibleTrigger asChild>
                <Button variant="outline" size="sm" aria-label={isReplyOpen ? 'Cancel reply' : 'Open reply box'}>
                    <MessageSquare className="mr-2 h-4 w-4"/> 
                    {isReplyOpen ? 'Cancel' : 'Reply'}
                </Button>
            </CollapsibleTrigger>
            <CollapsibleContent className="mt-4">
                 <div className="space-y-2">
                    <Textarea placeholder="Type your response to the user here..." className="bg-background" />
                    <Button size="sm">Submit Response</Button>
                </div>
            </CollapsibleContent>
        </Collapsible>
      </CardFooter>
    </Card>
  );
}
