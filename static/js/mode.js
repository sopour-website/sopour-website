(function(){var m;try{m=localStorage.getItem('sp-mode')}catch(e){}
if(m!=='day'&&m!=='night'){var h=+new Intl.DateTimeFormat('en-GB',{hour:'numeric',hourCycle:'h23',timeZone:'Asia/Kolkata'}).format(new Date());m=(h>=18||h<5)?'night':'day'}
document.documentElement.setAttribute('data-mode',m);
try{if('scrollRestoration' in history)history.scrollRestoration='manual'}catch(e){}})();
