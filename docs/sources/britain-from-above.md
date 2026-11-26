# Britain from Above (Aerofilms, 1919–1953)

Assessed 2026-11-25.

## Summary
These are digitised Aerofilms oblique and vertical aerial photographs. Historic Environment Scotland administers the site with Historic England and RCAHMW, and the Scottish images have SPW/SAW reference numbers. HES describes them as "historic aerial images of Britain taken from 1919 to 1953" (https://www.historicenvironment.scot/learn/archives-collections-and-libraries/britain-from-above/). Every image page has precise coordinates, which is excellent for Glasgow between the wars. The licence does not allow us to display the images.

## Licence
- Terms (https://britainfromabove.org.uk/content/terms-conditions): "That free use is limited to personal, individual and educational use." "No permission is given for any commercial use, distribution or reproduction in these terms." "Blogging Use": "You may copy solely these watermarked images to a blog or personal web page."
- Using images (https://britainfromabove.org.uk/buy-images): "All data, content and archival material on this site is subject to licensing terms and conditions." "There are no charges for Personal and Educational licences" but "a licence is still required and supply fees still apply." A "General Re-use" licence "allows licensing free of charge for limited re-use". It lists webpages with an audience of 500 or fewer per year as "No Charge".
- Image page footer: "© Historic Environment Scotland."

## Rights value
`link_only`. The watermarked blog-use clause and the free "General Re-use" licence both need a licence application or an acceptance step. Without that, store metadata and the page link only. Do not hotlink the JPGs.

## Access
- HTML only. No API, IIIF or JSON was found on the image page.
- robots.txt (https://britainfromabove.org.uk/robots.txt) is the default Drupal file. It disallows `/search/`, `/admin/` and `/user/*`, and **allows** `/en/image/<REF>` pages.
- Because search is disallowed, there is no compliant way to enumerate the Glasgow images automatically. References would have to be gathered by hand, for example from the HES blog, the trove.scot links and known SPW number runs.
- Verified fetch: https://britainfromabove.org.uk/en/image/SPW019453 works.

## Geodata
Excellent. Each image page lists Easting/Northing, longitude/latitude and NGR. For SPW019453 it gives: "Easting / Northing: 259265, 665368", "Longitude / Latitude: -4.2488974950163, 55.860949626658", "NS593654", with the parish "GLASGOW (CITY OF GLASGOW)". The bearing is only in the title text ("An oblique aerial photograph taken facing east"), so parse "facing (north|east|...)" to get a rough bearing. Note that the point is the subject location, not the camera position.

## Dates
Year only on most records (for example "1927"). Some records give a day.

## Coverage
- The HES BfA pages give no Glasgow total. A search snippet reports roughly 6,398 Scottish images on the site.
- Glasgow obliques seen in search results include SPW019452–SPW019490 (1927, George Square, Central Station and Queen Street), SPW027193–SPW027203 (1929) and SPW035738 (1931).
- **Estimate: 300–800 Glasgow images, 1927–1950s.** This is not verified, because search is robots-disallowed.

## Recommendation
**LINK-ONLY CURATED now, ASK PERMISSION for v2.** Hand-pick around 50–100 central Glasgow obliques (the 1927, 1929 and 1931 series) as `link_only` curated links using the page coordinates. Ask HES whether the free "General Re-use" licence covers a small non-commercial map app displaying thumbnails with attribution and a return link.
