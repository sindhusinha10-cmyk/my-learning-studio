import { Metadata } from 'next';
import { notFound } from 'next/navigation';
import SubjectDetail from '@/components/SubjectDetail';

interface Props {
  params: Promise<{ subject: string }>;
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { subject } = await params;
  return {
    title: `${subject.charAt(0).toUpperCase() + subject.slice(1)}  -  THE FORGE`,
    description: `Book creation pipeline for ${subject}`,
  };
}

export default async function SubjectPage({ params }: Props) {
  const { subject } = await params;
  
  // Validate subject exists
  const validSubjects = ['polity', 'history', 'economy', 'geography', 'english', 'science'];
  if (!validSubjects.includes(subject)) {
    notFound();
  }
  
  return <SubjectDetail subjectSlug={subject} />;
}