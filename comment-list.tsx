'use client';

import { CommentCard } from './comment-card';

interface CommentListProps {
  comments: any[]; // Accept any[] to support server data shape
}

export function CommentList({ comments }: CommentListProps) {
  if (!comments || comments.length === 0) {
    return <div>No comments found.</div>;
  }

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
      {comments.map((comment) => (
        <CommentCard key={comment.id || comment._id} comment={comment} />
      ))}
    </div>
  );
}
