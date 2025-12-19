'use client';

import { useState } from 'react';
import { Button } from '@/components/ui/button';
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { useToast } from '@/hooks/use-toast';
import { Loader2, Mail, Lock } from 'lucide-react';

export default function SignupForm({ onSwitchToSignin }: { onSwitchToSignin: () => void }) {
  const { toast } = useToast();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [username, setUsername] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSignup = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);

    try {
      const response = await fetch('http://localhost:8000/users/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          username,
          email,
          password,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        toast({
          variant: 'destructive',
          title: 'Registration Failed',
          description: data?.message || 'An error occurred during registration.',
        });
        setIsLoading(false);
        return;
      }

      toast({
        title: '🎉 Account created successfully!',
        description: 'Welcome to SentiSense. You can now sign in.',
      });
      setIsLoading(false);
      setTimeout(() => {
        onSwitchToSignin();
      }, 1500);
    } catch (error) {
      toast({
        variant: 'destructive',
        title: 'Registration Failed',
        description: 'Network error. Please try again.',
      });
      setIsLoading(false);
    }
  };

  return (
    <Card className="rounded-xl shadow-lg border-primary/10 bg-card/80 backdrop-blur-sm">
      <CardHeader className="text-center">
        <CardTitle className="text-2xl font-semibold">Create an Account</CardTitle>
        <CardDescription>
          Enter your information to register for the portal
        </CardDescription>
      </CardHeader>
      <CardContent>
        <form onSubmit={handleSignup} className="grid gap-4">
          <div className="grid gap-2">
            <Label htmlFor="username-signup">Username</Label>
            <Input
              id="username-signup"
              type="text"
              placeholder="Your name"
              required
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              disabled={isLoading}
              className="rounded-lg focus:border-primary"
            />
          </div>
          <div className="grid gap-2">
            <Label htmlFor="email-signup">Email</Label>
             <div className="relative">
                <Mail className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                <Input
                  id="email-signup"
                  type="email"
                  placeholder="mca.officer@gov.in"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  disabled={isLoading}
                  className="pl-10 rounded-lg focus:border-primary"
                />
            </div>
          </div>
          <div className="grid gap-2">
            <Label htmlFor="password-signup">Password</Label>
            <div className="relative">
                <Lock className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
                <Input
                  id="password-signup"
                  type="password"
                  required
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  disabled={isLoading}
                  className="pl-10 rounded-lg focus:border-primary"
                />
            </div>
          </div>
          <Button type="submit" className="w-full bg-primary text-primary-foreground font-bold hover:bg-accent hover:text-accent-foreground transition-colors rounded-lg text-base py-6 mt-2" disabled={isLoading}>
            {isLoading ? <Loader2 className="animate-spin" /> : 'Create an Account'}
          </Button>
           <div className="mt-4 text-center text-sm">
            Already have an account?{' '}
            <button type="button" onClick={onSwitchToSignin} className="underline text-primary font-semibold">
              Sign In
            </button>
          </div>
        </form>
      </CardContent>
    </Card>
  );
}
