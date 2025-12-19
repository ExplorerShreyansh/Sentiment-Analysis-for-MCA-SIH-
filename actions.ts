'use server';

import { reevaluateSentimentFeedback as reevaluate } from '@/ai/flows/reevaluate-sentiment-feedback';
import { answerCorporateQuestions as answer } from '@/ai/flows/answer-corporate-questions';
import { z } from 'zod';

const reevaluateSchema = z.object({
  comment: z.string(),
  feedback: z.enum(['thumbs_up', 'thumbs_down']),
});

export async function reevaluateSentiment(prevState: any, formData: FormData) {
  const validatedFields = reevaluateSchema.safeParse({
    comment: formData.get('comment'),
    feedback: formData.get('feedback'),
  });

  if (!validatedFields.success) {
    return {
      error: 'Invalid input.',
      data: null,
    };
  }

  try {
    const result = await reevaluate(validatedFields.data);
    return { error: null, data: result };
  } catch (error) {
    console.error('Error re-evaluating sentiment:', error);
    return {
      error: 'An unexpected error occurred. Please try again.',
      data: null,
    };
  }
}

const answerSchema = z.object({
  question: z.string().min(1, 'Question cannot be empty.'),
});

export async function answerCorporateQuestion(question: string) {
   const validatedFields = answerSchema.safeParse({ question });

   if (!validatedFields.success) {
     return { error: 'Invalid input.' };
   }

  try {
    const result = await answer({ question });
    return { answer: result.answer };
  } catch (error) {
    console.error('Error answering question:', error);
    return { error: 'Failed to get an answer from the AI assistant.' };
  }
}
