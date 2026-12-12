+++
title = "Making a Blog Static"
date = 2026-12-12
description = "Going through what powers AlexSage.com and why."
draft = false

[taxonomies]
tags = [ "meta", "zola", "github", "cloudflare", "ai", "fastcomments", "nfsn", "sveltia cms", "share2fedi", "fuse.js", "spaceship" ]
+++

Welcome!  This is my first post and it's mainly just going through what powers the site.  It was more work than I imagine but I feel it came out pretty well.  I also like knowing why people choose to do the things they do.  So it's only fair I share my thought process as well.

## The Domain

Call me old school but I like custom domains.  I understand they're a cost and a lot of the good ones are taken.  I would say that last argument is not as true as it used to be though.  We have a lot of TLDs (Top Level Domains e.g. .com) nowadays.

I've had this domain for a long time now.  I was using NameSilo but between an outage and their pricing increasing more than others, I decided to move to [Spaceship](https://www.spaceship.com/).  Honestly though just go with whatever is giving you the best deal currently.  [TLDes.com](https://tldes.com/all-tlds) is what I use because it's simple.

As for why alexsage.com.  Mainly because I've had it for a while now and I've been using AlexSage as my handle most places for a few years now.

## Hosting

Going in I knew I kind of wanted to go with a static site.  Which made hosting both extremely easy and hard.  Most people would just recommend GitHub or Cloudflare Pages, but I was trying to avoid relying on giant tech more than made sense.  I also believe in paying for services when it makes sense.

Now there are some great free static hosts these days that are smaller/indie.  You have [NeoCities](https://neocities.org/) trying to recreate the magic of GeoCities of the past.  There is also [NekoWeb](https://nekoweb.org/) which is similar but more anime I would say. Or if I wanted a simple blog [Bear Blog](https://bearblog.dev/) was considered.  I found that a little too simple and lacking in flexibility for me though. There are even more than that.  There are many that want the web to be unique and fun again.

Since I wanted flexibility for now and the future but didn't want to pay more than what I felt was needed (part of the reason I wanted static is lightweight) I was kind of at a crossroads.  Most shared hosting these days is understandably targeting dynamic sites (or site builders but I didn't want to get locked in anywhere).  So even though I don't think $5/m for hosting is a rip off it's not what I need.

I did eventually come across [NearlyFreeSpeech.Net](https://www.nearlyfreespeech.net/) (NFSN going forward).  Which is very unique for shared hosting.  In that you pay for what you use, and they still make sure everything is updated and maintained (outside of what you upload, obviously).  Which is perfect because part of the reason I wanted static was to make security easy.  With exploits becoming so common in the age of AI it just felt easier to have no real attack points but still have the server secure for me.  Plus their messaging and all that is amazing in my opinion.  They are however not the hosting I would suggest to the normal person.  If you aren't comfortable with or don't understand what SSH is I would say just find a traditional shared hosting.

## Content Management System vs Static Site Generator

Most of my experience on the web from the administrative side is honestly with CMS and forum software (shout out to [MyBB](https://mybb.com/) where I was staff for a short bit and had almost 9k posts).  While I have a good understanding of HTML and CSS (not so much JS admittedly) managing something like a blog by hand is just crazy.

Static Site Generators were made for this exact reason though.  They allow you to have the advantages of a static site (secure, fast, and easy to manage).  I've never really used them though.  I've tried a couple but it's obviously not as easy as say WordPress.  I looked at some of the common options [Hugo](https://gohugo.io/), [Pelican](https://getpelican.com/), and [Jekyll](https://jekyllrb.com/).  None felt right I guess though whether it be the language they use or how well they're maintained.

Eventually I came across [Zola](https://www.getzola.org/) which just felt right.  While I'm no programmer Rust was one language I kind of loved for the short bit I used it when I was trying to learn.  While Python is easier Rust felt more well baked if that makes sense.  But all of these would probably have worked and it comes down to personal preference. It also was a little easier with no dependencies to get it to work on my work computer if I so chose.

## GitHub

As I mentioned earlier, I was trying to avoid giant tech so why GitHub? There are a few reasons for this.  I wanted to be able to add to my website from anywhere (again I'm used to dynamic sites). There were a few ways I could do this.  I could just SSH into NFSN every time make a new post/page file and run their version of Zola. Or, I could also set up a git repository with a command that ran every time I updated it as well all hosted on NFSN.

There were two issues with that for me though.

1. NFSN isn't always using the latest and greatest.  They're always secure though.  This is mainly a side effect of them using FreeBSD I believe instead of Linux in this case.
2. I could install my own, but between the Zola install and Git repository I was using like 100 times the actual size of my website.  Which when you pay for what you use isn't ideal.

So I looked into other options.  [Codeberg](https://codeberg.org/) was an option I explored.  The only issue with them is you have to request access to use their build service.  Which makes sense because they have very limited resources compared to GitHub which is owned by Microsoft.  So just decided if I'm going to waste someone's money it might as well be a giant corporation.

## Cloudflare

So now why bring in another web giant into the mix?  Mainly because I found I wasn't actually taking the time to make posts or pages.  Not that Markdown is hard it's just while I'm comfortable using the terminal and SSH it's simply not convenient especially on a phone for example.  So back to the web I went seeing what the options were!

I almost went with a flat file CMS but it loses the advantages of static site and while lightweight most aren't well maintained.  Combined with security vulnerabilities popping up left and right at the time I kept digging.  Eventually coming across [Sveltia CMS](https://sveltiacms.app/) which is a web based admin panel basically for static site generators.

Bonus was it easily works with GitHub as well (well git in general).  I just needed a way for my site to handle authentication.  Which is why I used Cloudflare to create a worker basically to just pass on GitHub authentication to the CMS.

With that the site was pretty much in place from a technical point.

## Comments

Then I had to go and make it more complicated though.  I decided I wanted comments because well otherwise it feels like I'm talking to a wall I guess (which I might be).  I know comment services have been around for a long time.  What I didn't expect is that most are pretty expensive.  Like unless they're offering moderation services with them I don't know why people are paying for these companies.

I tried looking for some locally hosted options that are just comments.  They were all going to use a database or no longer maintained though.  At which point I might as well make the site dynamic.

[FastComments](https://fastcomments.com?via=alexsage) was the best option I could find.  They're about $1 a month which is more than my hosting but still reasonable I feel.  They do offer features like badges and stuff that I'll probably never use.  AI features which might be useful if this site becomes popular for some reason.  Basically while there are other options I don't feel any worth naming but I am still open to suggestions on this front.

## The Rest

[Fuse.js](https://www.fusejs.io/) for the search.  It's pretty lightweight with a fallback to DuckDuckGo for those who have JavaScript disabled.  Zola builds the search index, and while it does have a built-in search option that's different, the fuzzy search of Fuse.js is more user friendly.

Claude.ai mainly because I like Claude compared to other AIs.  But find and use what you feel is best.  Or go AI free it's far from required but I would be lying if I said it didn't make a lot of this easier and faster.

[Forgejo](https://forgejo.org/) is set up on my NAS for a backup of the GitHub repo.  But I try to limit how I access that from the outside for security reasons which is why I didn't use that as my primary repo. 3, 2, 1 backup strategy people!  Not that I'm doing that but I think 2 off site is pretty good and git automatically keeps old versions.

[Share2Fedi](https://s2f.kytta.dev/) helping out with the share feature.  Mainly for fediverse options like Mastodon.

## Conclusion

This was honestly a lot more work than I imagined to get set up how I would like it to be.  Compared to my experience of dynamic sites with a CMS.  Where small things like this would either be built in or an easy plugin to grab.  But I feel it is worth it because the site is snappy!  I'm not really locked in to anyone.  And since it's static there is a lot less to worry about security wise.

I would like to shout out [The Wilder Net](https://thewildernet.com/) which is a cool little project I came across recently in looking for a Reddit alternative (again).  Hopefully more sites like this come about allowing blogs like this to get some natural traction.
