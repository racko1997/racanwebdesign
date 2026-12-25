import type { MetadataRoute } from "next";
import { site } from "@/site.config";
const jezici = { bs: site.url, en: `${site.url}/en` };
export default function sitemap(): MetadataRoute.Sitemap {
  return [site.url, `${site.url}/en`].map((url) => ({ url, lastModified: new Date(), alternates: { languages: jezici } }));
}
