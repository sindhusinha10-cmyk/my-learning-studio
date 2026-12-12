import { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { getSubjectData } from '@/lib/subjectData';
import SubjectDetail from '@/components/SubjectDetail';

interface Props {
  params: Promise<{ subject: string }>;
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { subject } = await params;
  const subj = getSubjectData(subject);
  return {
    title: `${subj ? subj.name : subject.charAt(0).toUpperCase() + subject.slice(1)}  -  THE FORGE`,
    description: `Book creation pipeline for ${subject}`,
  };
}

export default async function SubjectPage({ params }: Props) {
  const { subject } = await params;
   
  // Validate subject exists in the canonical catalog (single source of truth)
  const subj = getSubjectData(subject);
  if (!subj) {
    notFound();
  }
   
  return <SubjectDetail subjectSlug={subject} />;
}