import Link from 'next/link'

export default function Footer() {
    return (
        <footer className="py-12 border-t border-gray-100 text-center text-gray-500 text-sm bg-white">
            <div className="max-w-7xl mx-auto px-4">
                <p>&copy; {new Date().getFullYear()} vCard QR Pro. All rights reserved.</p>
                <div className="mt-4 flex justify-center gap-6">
                    <Link href="/p/hovercode-alternative" className="hover:text-gray-900">Alternatives</Link>
                    <a href="#" className="hover:text-gray-900">Privacy</a>
                    <a href="#" className="hover:text-gray-900">Terms</a>
                </div>
                <div className="mt-6 flex justify-center">
                    <a
                      href="https://www.simpleanalytics.com?utm_source=vcardqrcodegenerator.com&utm_content=badge"
                      referrerPolicy="origin"
                      target="_blank"
                      rel="noopener noreferrer"
                    >
                      <img
                        src="https://simpleanalyticsbadges.com/vcardqrcodegenerator.com?background=edf3f4&text=677779&logo=ff4f64&radius=3&counter=false"
                        width={210}
                        height={50}
                        alt="Simple Analytics"
                        loading="lazy"
                        referrerPolicy="no-referrer"
                        crossOrigin="anonymous"
                      />
                    </a>
                </div>
            </div>
        </footer>
    )
}
