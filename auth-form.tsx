'use client';

import { useState, useRef } from 'react';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import LoginForm from './login-form';
import SignupForm from './signup-form';
import { cn } from '@/lib/utils';

export default function AuthForm() {
  const [activeTab, setActiveTab] = useState('sign-in');
  // Ref to allow child to trigger tab change after async action
  const setActiveTabRef = useRef(setActiveTab);
  setActiveTabRef.current = setActiveTab;

  return (
    <Tabs defaultValue="sign-in" value={activeTab} onValueChange={setActiveTab} className="w-full">
      <TabsList className="grid w-full grid-cols-2 bg-gray-200/70 dark:bg-gray-800/50 rounded-full p-1 h-11 shadow-inner">
        <TabsTrigger 
          value="sign-in" 
          className={cn(
            "rounded-full text-foreground/70 transition-all duration-300",
            activeTab === 'sign-in' && "bg-primary text-primary-foreground shadow-md"
          )}
        >
          Sign In
        </TabsTrigger>
        <TabsTrigger 
          value="sign-up" 
          className={cn(
            "rounded-full text-foreground/70 transition-all duration-300",
            activeTab === 'sign-up' && "bg-primary text-primary-foreground shadow-md"
          )}
        >
          Sign Up
        </TabsTrigger>
      </TabsList>
      <TabsContent value="sign-in" className="mt-6">
        <LoginForm onSwitchToSignup={() => setActiveTab('sign-up')} />
      </TabsContent>
      <TabsContent value="sign-up" className="mt-6">
        <SignupForm onSwitchToSignin={() => setActiveTabRef.current('sign-in')} />
      </TabsContent>
    </Tabs>
  );
}
