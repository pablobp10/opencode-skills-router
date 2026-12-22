import { Plugin } from '@opencode/plugin';
import { adaptiveListing, queryOf, shortenListing } from './lib/listing.js';

export { adaptiveListing, queryOf, shortenListing };

export default Plugin.define({
  id: 'skills-router',
  async setup(ctx) {
    await ctx.session.hook('context', (event) => {
      const query = queryOf(event);
      for (const part of event.system) {
        if (part.type === 'text' && typeof part.text === 'string' && part.text.includes('<available_skills>')) {
          part.text = query ? adaptiveListing(part.text, query) : shortenListing(part.text);
        }
      }
    });
  },
});
