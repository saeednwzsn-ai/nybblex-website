/* Site settings. Fill these in later. */
var NYBBLEX = {
  whatsappNumber: "",   /* digits with country code, e.g. 15551234567. Empty = WhatsApp buttons go to the contact page. */
  formEndpoint: "",     /* form handler URL (e.g. Formspree). Empty = form opens the visitor's email app to info@nybblex.com. */
  email: "info@nybblex.com"
};
var PFX=(document.querySelector('meta[name="nyb-prefix"]')||{}).content||"";
document.querySelectorAll("[data-wa]").forEach(function(a){
  if (NYBBLEX.whatsappNumber) { a.href = "https://wa.me/" + NYBBLEX.whatsappNumber + "?text=" + encodeURIComponent("Hello Nybblex, I would like a quote for a website."); a.target = "_blank"; }
  else a.href = PFX + "/contact/";
});
var h=document.querySelector(".hdr");
function s(){h.classList.toggle("solid",window.scrollY>30)}s();window.addEventListener("scroll",s,{passive:true});
var m=document.querySelector(".menu"),n=document.querySelector(".hdr nav");
if(m)m.addEventListener("click",function(){var o=n.classList.toggle("open");m.setAttribute("aria-expanded",o);h.classList.add("solid")});
var f=document.querySelector("form[data-quote]");
if(f)f.addEventListener("submit",function(e){
  if(NYBBLEX.formEndpoint){f.action=NYBBLEX.formEndpoint;f.method="POST";return;}
  e.preventDefault();var d=new FormData(f);
  var body="Name: "+d.get("name")+"\nEmail: "+d.get("email")+"\nPhone/WhatsApp: "+(d.get("phone")||"")+"\nCompany / website: "+(d.get("company")||"")+"\nInterested in: "+d.get("package")+"\n\n"+d.get("message");
  location.href="mailto:"+NYBBLEX.email+"?subject="+encodeURIComponent("Quote request: "+d.get("package"))+"&body="+encodeURIComponent(body);
});
