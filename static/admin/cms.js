// Sveltia CMS setup for alexsage.com: registers the site.img editor component,
// then starts the CMS. Config is in config.toml next to this file.

// Original images in content/ are not published (ignored_content in the site's
// config.toml), so posts must embed images with the site.img Zola component,
// which publishes a resized WebP. This component reads and writes that syntax:
//   {{ <site.img src="photo.webp" alt="..." caption="..." width={1200} /> }}

const attr = (value) => String(value ?? '').replace(/"/g, "'").replace(/\s+/g, ' ').trim();

const esc = (value) =>
  String(value ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

CMS.registerEditorComponent({
  id: 'site_img',
  label: 'Image',
  icon: 'image',
  fields: [
    { name: 'src', label: 'Image', widget: 'image' },
    { name: 'alt', label: 'Alt text', widget: 'string', required: false, hint: 'What the image shows. Leave empty only for decorative images.' },
    { name: 'caption', label: 'Caption', widget: 'string', required: false },
    { name: 'width', label: 'Width (px)', widget: 'number', value_type: 'int', required: false, hint: 'Default 800. Never upscales.' },
  ],
  // One component per line. The m flag makes it a block component.
  pattern: /^\{\{\s*<site\.img\s+([^\n]*?)\s*\/>\s*\}\}$/m,
  fromBlock: (match) => {
    const data = {};
    for (const [, key, quoted, braced] of match[1].matchAll(/(\w+)=(?:"([^"]*)"|\{([^}]*)\})/g)) {
      data[key] = quoted ?? braced;
    }
    if (data.width !== undefined) data.width = Number.parseInt(data.width, 10) || undefined;
    return data;
  },
  toBlock: ({ src, alt, caption, width } = {}) => {
    let out = `{{ <site.img src="${attr(src)}" alt="${attr(alt)}"`;
    if (caption) out += ` caption="${attr(caption)}"`;
    if (Number.isInteger(width) && width > 0 && width !== 800) out += ` width={${width}}`;
    return `${out} /> }}`;
  },
  toPreview: ({ src, alt, caption } = {}) =>
    src
      ? `<figure><img src="${esc(src)}" alt="${esc(alt)}" style="max-width:100%">${
          caption ? `<figcaption>${esc(caption)}</figcaption>` : ''
        }</figure>`
      : '',
});

CMS.init();
