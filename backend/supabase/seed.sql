-- Optional starter content for a fresh portfolio database.
-- Run after schema.sql in the Supabase SQL Editor.
-- All project URLs are intentionally NULL until real repositories/demos are supplied.

insert into public.categories (name, slug, description, display_order)
values
  ('Machine Learning', 'machine-learning', 'Predictive modelling and applied machine learning projects.', 1),
  ('Data Science', 'data-science', 'Data exploration, analysis and statistical modelling.', 2),
  ('AI Projects', 'ai-projects', 'AI-powered applications and intelligent systems.', 3)
on conflict (slug) do update set
  name = excluded.name,
  description = excluded.description,
  display_order = excluded.display_order;

insert into public.projects
  (title, slug, description, short_description, category_id, technologies, github_url, demo_url, featured, status, display_order)
values
  (
    'SMS Spam Detection',
    'sms-spam-detection',
    'A text classification project using CountVectorizer and Multinomial Naive Bayes to identify spam messages.',
    'Classifies SMS messages as spam or ham using a traditional NLP pipeline.',
    (select id from public.categories where slug = 'machine-learning'),
    array['Python', 'Scikit-learn', 'CountVectorizer', 'Multinomial Naive Bayes'],
    null, null, true, 'published', 1
  ),
  (
    'Student Performance Analyzer',
    'student-performance-analyzer',
    'A regression project exploring study-related features to estimate student performance.',
    'Uses study-related data and Linear Regression to estimate a performance index.',
    (select id from public.categories where slug = 'machine-learning'),
    array['Python', 'Pandas', 'Scikit-learn', 'Linear Regression'],
    null, null, true, 'published', 2
  ),
  (
    'E-commerce Analysis',
    'ecommerce-analysis',
    'An exploratory and regression-based analysis of customer engagement and spending patterns.',
    'Explores customer engagement patterns and regression-based prediction.',
    (select id from public.categories where slug = 'data-science'),
    array['Python', 'Pandas', 'Data Analysis', 'Regression'],
    null, null, false, 'published', 3
  ),
  (
    'Stat Saksham',
    'stat-saksham',
    'An AI-enabled learning and competency intelligence platform concept for personalized capacity building in India’s Official Statistical System.',
    'An AI learning platform concept featuring competency-gap analysis and RAG-based quiz generation.',
    (select id from public.categories where slug = 'ai-projects'),
    array['React', 'FastAPI', 'RAG', 'Supabase', 'Python'],
    null, null, true, 'published', 4
  )
on conflict (slug) do update set
  title = excluded.title,
  description = excluded.description,
  short_description = excluded.short_description,
  category_id = excluded.category_id,
  technologies = excluded.technologies,
  featured = excluded.featured,
  status = excluded.status,
  display_order = excluded.display_order;

insert into public.skills (name, group_name, display_order)
values
  ('Python', 'Languages', 1),
  ('JavaScript', 'Languages', 2),
  ('SQL', 'Languages', 3),
  ('Machine Learning', 'AI & Machine Learning', 1),
  ('Pandas', 'AI & Machine Learning', 2),
  ('NumPy', 'AI & Machine Learning', 3),
  ('Scikit-learn', 'AI & Machine Learning', 4),
  ('React', 'Web & Backend', 1),
  ('FastAPI', 'Web & Backend', 2),
  ('HTML', 'Web & Backend', 3),
  ('CSS', 'Web & Backend', 4),
  ('Git', 'Tools', 1),
  ('GitHub', 'Tools', 2),
  ('VS Code', 'Tools', 3),
  ('Supabase', 'Tools', 4)
on conflict do nothing;

insert into public.profile
  (name, role, tagline, about, location, email, github_url, linkedin_url)
select
  'PATIL SANTHOSH',
  'AI & Machine Learning Engineer',
  'Building intelligent solutions that turn data into meaningful experiences.',
  'I am an AI Engineering student interested in machine learning, intelligent applications and full-stack development. I enjoy turning practical problems into useful software.',
  'India',
  '',
  'https://github.com/PATIL-SANTHOSH',
  ''
where not exists (select 1 from public.profile);
