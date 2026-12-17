import os,re
g='android/app/build.gradle';t=open(g).read();n=str(100+int(os.environ.get('GITHUB_RUN_NUMBER','1')))  # stays above the version already uploaded to Play
t=re.sub(r'versionCode\s+\d+','versionCode '+n,t);t=re.sub(r'versionName\s+"[^"]*"','versionName "1.0.'+n+'"',t);open(g,'w').write(t);print('version',n)
