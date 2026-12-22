import { Plugin } from '@opencode/plugin';
import { shortenListing } from './lib/listing.js';

export { shortenListing };

export default Plugin.define({
  id: 'skills-router',
  async setup(ctx) {
    await ctx.session.hook('context', (event) => {
      for (const part of event.system) {
        if (part.type === 'text' && typeof part.text === 'string' && part.text.includes('<available_skills>')) {
          part.text = shortenListing(part.text);
        }
      }
    });
  },
});
