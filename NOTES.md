Broke: min_years kept the last number ("0-2 yrs" became 2), so those freshers were dropped.
Broke: normalize_city only aliased exact lowercase ("Bangalore" stayed "Bangalore").
Broke: dedupe compared company, title, and city with case intact, so "pune" and "DATA ANALYST" both stayed.
Changed: min_years returns the smallest number. Fresher/intern text is still 0.
Changed: aliases match any case. dedupe key is casefolded company + title + normalized city.
Changed: the URL is not part of identity, so a utm_* copy is the same post. The first copy is kept.
Changed: search() and GET /jobs?city=Pune&q=analyst. q matches the title. Newest posted_on first.
Threw away: duplicate rows (case, city aliases, and tracking-link copies). Mobile page is GET /.
Page: https://job-feed-starter-six.vercel.app/  API: /jobs?city=Pune&q=analyst
