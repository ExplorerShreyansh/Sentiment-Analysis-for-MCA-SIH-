import AuthForm from '@/components/auth/auth-form';
import Image from 'next/image';
import { FileText } from 'lucide-react';

export default function AuthenticationPage() {
  return (
    <div className="w-full min-h-screen flex items-center justify-center bg-gray-50 dark:bg-gray-900 p-4 relative overflow-hidden">
      <div className="absolute inset-0 z-0">
          <div className="absolute inset-0 bg-gradient-to-br from-blue-50 to-white dark:from-blue-900/10 dark:to-gray-900" />
          <Image
              src="/emblem.svg"
              alt="Ashoka Chakra"
              layout="fill"
              objectFit="cover"
              className="opacity-[0.02] dark:opacity-[0.03]"
          />
      </div>
      <div className="relative z-10 w-full max-w-md">
         <div className="text-center mb-8">
            <div className="inline-flex items-center gap-3">
                <FileText className="h-10 w-10 text-primary" />
                <h1 className="text-4xl font-headline font-bold text-primary">SentiSense</h1>
            </div>
             <p className="text-balance text-muted-foreground mt-2 border-b-2 border-accent/80 pb-3">
              Ministry of Corporate Affairs
            </p>
             <p className="text-balance text-sm text-muted-foreground/80 mt-3 italic">
              AI-powered insights for better policymaking.
            </p>
          </div>
        <AuthForm />
      </div>
    </div>
  );
}
