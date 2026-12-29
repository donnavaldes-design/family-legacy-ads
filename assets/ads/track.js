// Ad tracking for the ad pages: the ad account's Meta Pixel and Hyros. Loads after /assets/pixel.js, and only if that file started the
// pixel, so both stay off on preview addresses and for anyone who tapped "Don't share my visits".
(function (f, b) {
  if (!f.fbq) return;
  // Meta. trackSingle, because /assets/pixel.js has already sent PageView to the site's own pixel. Lead and Schedule go to both.
  // autoConfig off stops the pixel from reading buttons and form fields.
  var ID = '1170562402611625';
  fbq('set', 'autoConfig', false, ID);
  fbq('init', ID);
  fbq('trackSingle', ID, 'PageView');
  // Hyros gets the visit and the ad link that brought it. On its own it also reads name, phone, email and ZIP fields as they are typed,
  // before the visitor agrees to anything. The "hyros-ignore" class on every field in the form stops that. Keep it there: the privacy page
  // promises that mobile numbers are never shared for marketing.
  var s = b.createElement('script');
  s.async = true;
  s.src = 'https://214337.t.hyros.com/v1/lst/universal-script?ph=b51d86404b1b0415d72301a86abc73a29f93eb688420a26924fce23cedd9e03e&tag=!clicked&ref_url=' + encodeURIComponent(b.URL);
  b.head.appendChild(s);
})(window, document);
