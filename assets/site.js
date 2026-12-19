/* Site settings. */
var NYBBLEX = {
  bookingUrl: "https://calendly.com/saeed-nwz/15min",                 /* Calendly / Cal.com / Google booking link. Empty = goes to the contact form. */
  formEndpoint: "/contact.php",   /* handler on our own hosting */
  email: "info@nybblex.com",
  gaId: "G-42LDKS954R"             /* Google Analytics 4. Loads only after the visitor accepts cookies. */
};
/* analytics events: recorded only when Google Analytics has been loaded */
function track(name){if(window.gtag)window.gtag("event",name)}
var PFX=(document.querySelector('meta[name="nyb-prefix"]')||{}).content||"";
if (NYBBLEX.bookingUrl) document.querySelectorAll("[data-call],a[href*='topic=call']").forEach(function(a){ a.href = NYBBLEX.bookingUrl; a.target = "_blank"; a.rel = "noopener"; });
var h=document.querySelector(".hdr");
var wb=document.querySelector(".wa");
// The floating call button stays away from the hero and the closing call-to-action, which have their own buttons.
function floatOk(){var top=document.querySelector(".hero,.page-hero"),end=document.querySelector(".big-cta")||document.querySelector("footer");return window.scrollY>600&&(!top||top.getBoundingClientRect().bottom<0)&&(!end||end.getBoundingClientRect().top>window.innerHeight)}
function s(){h.classList.toggle("solid",window.scrollY>30);if(wb)wb.classList.toggle("on",floatOk())}s();window.addEventListener("scroll",s,{passive:true});
var m=document.querySelector(".menu"),n=document.querySelector(".hdr nav");
if(m)m.addEventListener("click",function(){var o=n.classList.toggle("open");m.setAttribute("aria-expanded",o);h.classList.add("solid")});
var f=document.querySelector("form[data-quote]");
if(f){
  if(/[?&]topic=call/.test(location.search)) f.elements["package"].value="15-minute call";
  var st=f.querySelector(".status"), sb=f.querySelector('button[type="submit"]');
  var say=function(t,ok){st.hidden=false;st.textContent=t;st.className="status "+(ok?"ok":"err")};
  var mail=function(){var d=new FormData(f);
    var body="Name: "+d.get("name")+"\nEmail: "+d.get("email")+"\nPhone: "+(d.get("phone")||"")+"\nCompany / website: "+(d.get("company")||"")+"\nInterested in: "+d.get("package")+"\n\n"+d.get("message");
    location.href="mailto:"+NYBBLEX.email+"?subject="+encodeURIComponent("Request: "+d.get("package"))+"&body="+encodeURIComponent(body)};
  f.addEventListener("submit",function(e){
    e.preventDefault();sb.disabled=true;say("Sending...",true);
    fetch(PFX+NYBBLEX.formEndpoint,{method:"POST",body:new URLSearchParams(new FormData(f))})
      .then(function(r){return r.json()})
      .then(function(j){if(!j.ok)throw 0;track("generate_lead");f.reset();say("Thank you. Your message has been sent.",true)})
      .catch(function(){say("We could not send this from the page. Your email app will open so you can send it to "+NYBBLEX.email+".",false);mail()})
      .then(function(){sb.disabled=false});
  });
}

var calm=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
/* services tabs (all sections stay visible without JavaScript) */
var tabs=[].slice.call(document.querySelectorAll("[data-tab]")), panels=[].slice.call(document.querySelectorAll("[data-panel]"));
if(tabs.length){
  var show=function(k){tabs.forEach(function(t){t.setAttribute("aria-selected",t.dataset.tab===k)});panels.forEach(function(p){p.hidden=p.dataset.panel!==k})};
  var fromHash=function(){var el=location.hash&&document.getElementById(location.hash.slice(1));var p=el&&el.closest("[data-panel]");show(p?p.dataset.panel:"websites");if(p)setTimeout(function(){el.scrollIntoView({behavior:"instant"})},80)};
  tabs.forEach(function(t){t.addEventListener("click",function(){show(t.dataset.tab)})});
  window.addEventListener("hashchange",fromHash);fromHash();
}
/* chat demo */
var dm=document.querySelector("[data-demo]");
if(dm&&!calm){
  var lines=[].slice.call(dm.querySelectorAll(".demo-log p")),i=0;
  var step=function(){
    if(i===lines.length){setTimeout(function(){lines.forEach(function(l){l.classList.add("off")});i=0;setTimeout(step,500)},4500);return}
    lines[i++].classList.remove("off");setTimeout(step,1500)};
  lines.forEach(function(l){l.classList.add("off")});setTimeout(step,600);
}
/* reveal on scroll */
if(!calm&&"IntersectionObserver" in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}})},{threshold:0,rootMargin:"0px 0px -40px 0px"});
  document.querySelectorAll(".bento,.work-grid,.vcs,.steps,.tiers,.sx,.log,.flow,.tgrid").forEach(function(el){if(el.getBoundingClientRect().top>innerHeight){el.classList.add("pre");io.observe(el)}});
}
/* only one testimonial plays at a time */
document.addEventListener("play",function(e){document.querySelectorAll("video").forEach(function(v){if(v!==e.target)v.pause()})},true);
/* featured testimonial: branded cover until clicked */
[].forEach.call(document.querySelectorAll("[data-spot]"),function(sp){
  var v=sp.querySelector("video"),cv=sp.querySelector(".spot-cover");v.controls=false;sp.classList.add("covered");
  cv.addEventListener("click",function(){sp.classList.remove("covered");v.controls=true;v.play();v.focus()});
  v.addEventListener("ended",function(){v.load();v.controls=false;sp.classList.add("covered")});
});
/* quotes carousel */
var cr=document.querySelector("[data-carousel]");
if(cr){var sl=[].slice.call(cr.querySelectorAll(".slide")),nav=cr.querySelector(".c-nav"),dots=cr.querySelector(".dots"),at=0,hold=false,timer;
  var go=function(n){at=(n+sl.length)%sl.length;sl.forEach(function(x,i){x.classList.toggle("on",i===at);x.setAttribute("aria-hidden",i!==at)});[].forEach.call(dots.children,function(d,i){d.setAttribute("aria-current",i===at)})};
  var auto=function(){clearInterval(timer);if(!calm)timer=setInterval(function(){if(!hold)go(at+1)},6000)};
  sl.forEach(function(_,i){var d=document.createElement("button");d.type="button";d.setAttribute("aria-label","Quote "+(i+1));d.addEventListener("click",function(){go(i);auto()});dots.appendChild(d)});
  cr.querySelector("[data-prev]").addEventListener("click",function(){go(at-1);auto()});
  cr.querySelector("[data-next]").addEventListener("click",function(){go(at+1);auto()});
  ["mouseenter","focusin"].forEach(function(e){cr.addEventListener(e,function(){hold=true})});
  ["mouseleave","focusout"].forEach(function(e){cr.addEventListener(e,function(){hold=false})});
  cr.classList.add("js");nav.hidden=false;go(0);auto();}

/* cookie choice: nothing optional loads unless the visitor accepts */
(function(){
  var box=document.querySelector(".ck");if(!box)return;
  var KEY="nyb-consent",get=function(){try{return localStorage.getItem(KEY)}catch(e){return null}};
  var ID=NYBBLEX.gaId,live=/(^|\.)nybblex\.com$/.test(location.hostname);
  var analytics=function(on){
    window["ga-disable-"+ID]=!on;
    if(!on){document.cookie.split(";").forEach(function(c){var n=c.split("=")[0].trim();if(n.indexOf("_ga")===0)["",";domain=.nybblex.com",";domain="+location.hostname].forEach(function(d){document.cookie=n+"=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/"+d})});return}
    if(window.gtag||!live)return;
    window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
    gtag("js",new Date());gtag("config",ID);
    var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+ID;document.head.appendChild(s);
  };
  if(get()==="yes")analytics(true);
  document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a");if(!a)return;if(a.href.indexOf("calendly.com")>-1)track("book_call_click");else if(a.href.indexOf("mailto:")===0)track("email_click")});
  var show=function(on){box.hidden=!on;document.body.classList.toggle("ck-open",on)};
  if(!get())show(true);
  box.addEventListener("click",function(e){var v=e.target.getAttribute("data-ck");if(!v)return;try{localStorage.setItem(KEY,v)}catch(x){}show(false);analytics(v==="yes")});
  [].forEach.call(document.querySelectorAll("[data-ck-open]"),function(b){b.addEventListener("click",function(){show(true);box.querySelector("button").focus()})});
})();
