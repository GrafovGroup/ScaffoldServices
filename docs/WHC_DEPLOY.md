# Deploy the bilingual release on WHC

The public site uses `https://scaffoldservices.ca` as its canonical origin. WHC serves the static pages and Formspree receives live quote requests from both languages.

## Prepare the destination

1. Open **cPanel → Domains** and confirm the document root assigned to `scaffoldservices.ca`. Give this site its own root when the account hosts another website. Confirm that `www.scaffoldservices.ca` serves the same root. Record the hosting IP supplied by WHC. [WHC domain setup](https://help.whc.ca/en/articles/626190-how-do-i-add-a-second-domain-to-my-hosting-addon-domain-or-alias)
2. Save a backup of the current website files, including hidden files, outside the public directory. Review the existing `.htaccess` for cPanel-managed sections or application rules. Preserve those and any existing `.well-known` validation files when installing the release configuration. [WHC File Manager](https://help.whc.ca/en/articles/627250-how-to-use-the-file-manager)
3. Check the delegation served by the `.ca` parent and query its named servers for the current web, mail and verification records. A registrar’s parking zone can hold different records. Save the active records, their TTLs and the prior web destination. If a delegation change is already in progress, check both zones before editing either.

## Stage and verify the files

1. Build the public bundle with `python3 build.py --release-candidate`. The release reads `FORMSPREE_ENDPOINT` from [site_data.py](../site_data.py). Check that the generated English and French forms use that public address and confirm the project and notification recipient in Formspree. The private preview uses a local quote receiver.
2. Upload **the contents of `dist-release/`** to this domain’s document root. Its `index.html`, `fr/`, `assets/`, `robots.txt` and `sitemap.xml` belong directly inside that root. In File Manager, turn on **Show Hidden Files (dotfiles)** and verify both `.htaccess` and `fr/.htaccess`. The French file selects the French error page for missing paths under `/fr/`.
3. Before changing public web records, test the intended server using the actual hostname. For example, set `whc_ip` to the confirmed hosting IP and run the checks below. Each `--resolve` affects only that request. HTTPS checks require a certificate valid for the hostname. Confirm certificate coverage for both names in **cPanel → SSL/TLS Status**. [WHC AutoSSL guidance](https://clients.whc.ca/en/knowledgebase/2193/)

```sh
curl --resolve "scaffoldservices.ca:443:$whc_ip" -I https://scaffoldservices.ca/
curl --resolve "www.scaffoldservices.ca:80:$whc_ip" -I 'http://www.scaffoldservices.ca/fr/soumission/?city=Toronto'
curl --resolve "scaffoldservices.ca:443:$whc_ip" -i https://scaffoldservices.ca/fr/essai-introuvable
```

Expect a 200 homepage, a 308 redirect to the HTTPS apex preserving the French path and city query, and a 404 response with French content. Check an English missing page and a missing asset for status 404. Check that `/robots.txt` allows crawling and that `/sitemap.xml` lists the HTTPS apex. Apache serves each language’s error document internally. The redirect rules leave certificate challenges and host-managed API requests alone. [Apache error documents](https://httpd.apache.org/docs/2.4/mod/core.html#errordocument)

## Cut over and confirm delivery

With authorization, update the web records at the active DNS provider to the target supplied by WHC. Review both IPv4 and IPv6 answers and check again from independent resolvers. Keep unrelated mail, verification and service records intact. Recheck direct HTTPS, both redirect variants, city pages and language switching against public DNS. If WHC still serves a parked page, check the document root and the active delegation before making further changes.

Send a synthetic quote from each language with the intended recipient’s approval. Confirm that Formspree received the selected city and project details, that the website presented the matching receipt, and that the recipient received the notification. If a release needs rollback, restore the saved website files and the specific web record values changed during cutover.
