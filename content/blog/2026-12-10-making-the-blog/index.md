+++
title = "Making the Blog"
date = 2026-12-10
description = "Going through what powers AlexSage.com and why."
draft = true

[taxonomies]
tags = [ "meta", "zola", "github", "cloudflare", "ai", "fastcomments", "nfsn", "sveltia cms", "share2fedi", "fuse.js", "spaceship" ]
+++

## The Domain

Call me old school but I like custom domains.  I understand they're a cost and a lot of the good ones are taken.  I would say that last argument is not as true as it used to be though.  We have a lot of TLDs (Top Level Domains e.g. .com) now a days.

I've had this domain for a long time now.  I was using NameSilo but between an outage their pricing increasing more than others decided to move to [SpaceShip](https://www.spaceship.com/).  Honestly though just go with whatever is giving you the best deal currently.  [TLDes.com](https://tldes.com/all-tlds) is what I use because it's simple.

As for why alexsage.com.  Mainly because I've had it for a while now and I've been using AlexSage as my handle most places.

## Hosting

Going in I knew I kind of wanted to go with a static site.  Which made hosting both extremely easy and hard.  Most people would just recommend GitHub or Cloudflare pages, but I was trying to avoid relying on giant tech more than made sense.  I also believe it paying for services when it makes sense.

Now there are some great free static hosts these days that are smaller/indy like.  You have [NeoCities](https://neocities.org/) trying to recreate the magic of GeoCities of the past.  There is also [NekoWeb](https://nekoweb.org/) which is similar but more anime I would say. Or if I wanted a simple blog [Bear Blog](https://bearblog.dev/) was considered.  I found that a little too simple and lacking in flexibility for me though. There are even more than that.  There are many that want the web to be unique and fun again.

Since I wanted flexibility for now and the future but didn't want to pay more than what I felt was needed (part of the reason I wanted static is lightweight) I was kind of at a crossroads.  Most shared hosting these days is understandably targeting dynamic sites (or site builders but I didn't want to get locked in anywhere).  So even though I don't think $5/m for hosting is a rip off it's not what I need.

I did eventually come across [NearlyFreeSpeech.Net](https://www.nearlyfreespeech.net/) (NFSN going forward).  Which is very unique for shared hosting.  In that you pay for what you use, and they still make sure everything is updated and maintained (outside of you upload obviously).  Which is perfect because part of the reason I wanted static was to make security easy.  With exploits becoming so common in the age of AI it just felt easier to have no real attack points but still have the server secure for me.  Plus their messaging and all that is amazing in my opinion.  They are however not the hosting I would suggest to the normal person.  If you aren't confortable or understand what SSH is I would say just find a tradtional shared hosting.

## Content Management System vs Static Site Generator

Most of my experience on the web from the administrative side is honestly with CMS and Forum software(shout out to [MyBB](https://mybb.com/) where I was staff for short bit and had almost 9k posts).  While I have a good understanding of HTML and CSS (not so much JS admittedly) managing something like a blog by hand is just crazy.

Static Site Generators were made for this exact reason though.  They allow you have the advantages of static site (secure, fast, and easy to manage).  I've never really used them though.  I've tried a couple but it's obviously not as easy as say WordPress.  I looked at some of the common options [Hugo](https://gohugo.io/), [Pelican](https://getpelican.com/), and [Jekyll](https://jekyllrb.com/) mainly because JavaScript always just looks and feels like a mess to me.

Eventually I came across [Zola](https://www.getzola.org/) which just felt right.  While I'm no programmer Rust was one language I kind of loved for the short bit I used it when I was trying to learn.  While python is easier Rust felt more well baked if that makes sense.  But all of these would have probably worked and comes down to personal preference. It also was a little easier with no dependencies to get it to work on my work computer if I so chose.

## GitHub

As I mentioned earlier, I was trying to avoid giant tech so why GitHub? There are a few reasons for this.  I wanted to be able to add to my website from anywhere (again I'm used to dynamic sites).
