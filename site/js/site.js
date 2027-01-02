(function(){
var b=document.getElementById("bg"),m=document.getElementById("mp");
function setMenu(open){m.hidden=!open;b.setAttribute("aria-expanded",String(open))}
b.addEventListener("click",function(){setMenu(m.hidden)});
document.addEventListener("click",function(ev){if(!m.hidden&&!m.contains(ev.target)&&!b.contains(ev.target))setMenu(false)});
m.addEventListener("click",function(ev){if(ev.target.closest("a"))setMenu(false)});
document.addEventListener("keydown",function(ev){if(ev.key==="Escape"&&!m.hidden){setMenu(false);b.focus()}});
document.addEventListener("focusin",function(ev){if(!m.hidden&&!m.contains(ev.target)&&!b.contains(ev.target))setMenu(false)});
if(window.matchMedia){var mq=matchMedia("(min-width:1141px)"),cl=function(){if(mq.matches&&!m.hidden)setMenu(false)};if(mq.addEventListener)mq.addEventListener("change",cl);else mq.addListener(cl)}
var cfe=document.getElementById("cfg"),CF=cfe?JSON.parse(cfe.textContent):null,cf=document.getElementById("cf"),er=document.getElementById("cf-err");
if(cf&&CF){;cf.addEventListener("click",function(ev){
var t=ev.target.closest("[data-send]");if(!t)return;
var bad=[];["f-name","f-msg"].forEach(function(id){var f=document.getElementById(id);if(!f.value.trim()){f.setAttribute("aria-invalid","true");bad.push(f)}else f.removeAttribute("aria-invalid")});
if(bad.length){bad.forEach(function(f){f.setAttribute("aria-describedby","cf-err")});var nm=bad.map(function(f){return f.dataset.err}).join(", ");er.textContent="";er.hidden=false;setTimeout(function(){er.textContent=(document.documentElement.lang==="es"?"Falta: ":"Missing: ")+nm},50);bad[0].focus();return}
er.hidden=true;
var L=[CF.intro,""];CF.rows.forEach(function(r){var v=document.getElementById(r[1]).value.trim();if(v)L.push(r[0]+": "+v)});
var msg=L.join("\n");
if(t.dataset.send==="wa"){window.open("https://wa.me/"+CF.wa+"?text="+encodeURIComponent(msg),"_blank","noopener")}
else{location.href="mailto:"+CF.mail+"?subject="+encodeURIComponent(CF.subject)+"&body="+encodeURIComponent(msg)}})}
["f-name","f-msg"].forEach(function(id){var f=document.getElementById(id);if(f)f.addEventListener("input",function(){if(f.value.trim()){f.removeAttribute("aria-invalid");f.removeAttribute("aria-describedby");if(er&&!document.querySelector("#cf [aria-invalid]"))er.hidden=true}})});
var st=document.getElementById("copystat");
document.querySelectorAll("[data-copy]").forEach(function(c){c.addEventListener("click",function(){
var u=c.dataset.copy,ok=function(){if(st){st.textContent=c.dataset.done;setTimeout(function(){st.textContent=""},3000)}};
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(ok,function(){window.prompt("",u)})}else{window.prompt("",u)}})});
var v=document.querySelector("video.o-logovid"),pb=document.getElementById("vpause");
if(v){var rm=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches,sd=navigator.connection&&navigator.connection.saveData;
if(rm||sd){if(pb)pb.hidden=true;v.preload="metadata"}
else if("IntersectionObserver" in window){new IntersectionObserver(function(es,o){if(es[0].isIntersecting){o.disconnect();var go=function(){v.play().catch(function(){})};if(document.readyState==="complete")go();else window.addEventListener("load",go)}}).observe(v)}else{v.play().catch(function(){})}
if(pb)v.addEventListener("ended",function(){pb.textContent=pb.dataset.play});
if(pb)pb.addEventListener("click",function(){if(v.ended){v.currentTime=0}if(v.paused){v.play();pb.textContent=pb.dataset.pause}else{v.pause();pb.textContent=pb.dataset.play}})}
})();
/* Bot del globo de WhatsApp (site/bot/). Si cambias bot.js o bot.css, sube el número de v. */
(function(){var s=document.createElement("script");s.src="/bot/bot.js?v=1";document.body.appendChild(s)})();
