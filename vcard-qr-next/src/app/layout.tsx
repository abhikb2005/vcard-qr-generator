import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "@/globals.css";
import Script from "next/script";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "Editable Dynamic QR Codes — Print Once, Update Anytime",
  description:
    "Create editable dynamic QR codes for events, cards, and signs. Update the destination after printing and see scan activity from one dashboard.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <head>
        {/* AdSense */}
        <Script
          async
          src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1206702185649949"
          crossOrigin="anonymous"
          strategy="afterInteractive"
        />
        {/* Consent Mode / Banner */}
        <Script src="/consent.js" strategy="beforeInteractive" />
        {/* GTM / GA4 */}
        <Script
          async
          src="https://www.googletagmanager.com/gtag/js?id=G-E90B41BNEH"
          strategy="afterInteractive"
        />
        <Script id="google-analytics" strategy="afterInteractive">
          {`
            window.dataLayer = window.dataLayer || [];
            function gtag(){dataLayer.push(arguments);}
            gtag('js', new Date());
            gtag('config', 'G-E90B41BNEH', {
              linker: {
                domains: ['www.vcardqrcodegenerator.com'],
                accept_incoming: true
              }
            });
          `}
        </Script>
      </head>
      <body
        className={`${geistSans.variable} ${geistMono.variable} antialiased`}
      >
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify({
              "@context": "https://schema.org",
              "@graph": [
                {
                  "@type": "Organization",
                  "name": "vCard QR Code Generator",
                  "url": "https://vcardqrcodegenerator.com",
                  "description":
                    "Free, privacy-first vCard QR code generator. Create static vCard 3.0 QR codes in your browser with no signup and no data collection.",
                  "sameAs": [
                    "https://www.uneed.best/tool/vcard-qr-code-generator",
                    "https://nicklaunches.com/products/vcard-qr-code-generator/"
                  ]
                },
                {
                  "@type": "SoftwareApplication",
                  "name": "vCard QR Code Generator",
                  "applicationCategory": "UtilitiesApplication",
                  "operatingSystem": "Web",
                  "url": "https://vcardqrcodegenerator.com",
                  "description":
                    "Free static vCard QR code generator with client-side privacy, CSV bulk generation, and optional one-time logo customization.",
                  "offers": [
                    {
                      "@type": "Offer",
                      "name": "Free static vCard QR generator",
                      "price": "0",
                      "priceCurrency": "USD"
                    },
                    {
                      "@type": "Offer",
                      "name": "One-time logo customization",
                      "price": "4.99",
                      "priceCurrency": "USD"
                    }
                  ]
                }
              ]
            }),
          }}
        />
        {children}
      </body>
    </html>
  );
}
