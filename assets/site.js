(function(){
  var b=document.querySelector('.menu-btn'),n=document.querySelector('nav.main');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)})}
  // Funding router: send the visitor to the partner that fits their monthly revenue.
  document.querySelectorAll('[data-router]').forEach(function(r){
    var s=r.querySelector('select'),out=r.querySelector('.result');
    if(!s||!out)return;
    s.addEventListener('change',function(){
      var v=s.value,html='';
      if(v==='low'){html='<strong>Best fit: Bank Breezy.</strong> Built for businesses doing $3,000–$15,000 a month. One application goes to multiple funders, and it starts with a soft credit pull.<a class="btn btn-red" rel="sponsored noopener" target="_blank" href="'+r.dataset.bb+'">Start my Bank Breezy application →</a>';}
      else if(v==='high'){html='<strong>Best fit: David Allen Capital.</strong> Built for businesses doing $15,000+ a month with 3 months of business bank statements. Your file is shopped to a network of funders.<a class="btn btn-red" rel="sponsored noopener" target="_blank" href="'+r.dataset.dac+'">Start my DAC application →</a>';}
      else if(v==='under'){html='<strong>Not yet.</strong> Revenue-based funding needs steady deposits, usually at least $3,000 a month. Read <a href="/blog/get-business-funding-ready/">how to get funding-ready</a> and come back when deposits are steady.';}
      out.innerHTML=html;out.classList.toggle('show',!!html);
    });
  });
})();
